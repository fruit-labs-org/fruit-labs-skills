#!/usr/bin/env python3
"""WCAG 2.x contrast checker for design-token colour pairs.

Reads a DTCG (Design Tokens Format Module 2025.10) token file, resolves
"{group.token}" aliases, and checks foreground/background pairs against
WCAG 2.2 thresholds: 4.5:1 text (SC 1.4.3), 3:1 large text (SC 1.4.3),
3:1 UI components and focus rings (SC 1.4.11).

Usage:
  python3 contrast_check.py --tokens tokens.tokens.json --pairs pairs.json
  python3 contrast_check.py --pair "#6b7280" "#ffffff" --min 4.5

pairs.json:
  [{"fg": "theme.light.text.muted", "bg": "theme.light.surface.base",
    "kind": "text"}]           # kind: text | large-text | ui  (or "min": 4.5)

Colour values supported: hex strings (#rgb, #rrggbb, #rrggbbaa) and DTCG
colour objects with colorSpace "srgb" (or any space that carries a "hex"
fallback). Foregrounds with alpha are composited over the background.
Exit code: 0 all pass, 1 any fail, 2 bad input. Read-only: writes nothing.
"""
import argparse
import json
import re
import sys

THRESHOLDS = {"text": 4.5, "large-text": 3.0, "ui": 3.0}
ALIAS = re.compile(r"^\{([^{}]+)\}$")


class TokenError(Exception):
    pass


def lookup(tree, path):
    node = tree
    for part in path.split("."):
        if not isinstance(node, dict) or part not in node:
            raise TokenError("token not found: " + path)
        node = node[part]
    if not isinstance(node, dict) or "$value" not in node:
        raise TokenError("not a token (no $value): " + path)
    return node


def resolve(tree, path, seen=None):
    seen = seen or []
    if path in seen:
        raise TokenError("alias cycle: " + " -> ".join(seen + [path]))
    value = lookup(tree, path)["$value"]
    if isinstance(value, str):
        m = ALIAS.match(value.strip())
        if m:
            return resolve(tree, m.group(1), seen + [path])
    return value


def parse_hex(text):
    h = text.strip().lstrip("#")
    if len(h) in (3, 4):
        h = "".join(c * 2 for c in h)
    if len(h) not in (6, 8) or not re.fullmatch(r"[0-9a-fA-F]+", h):
        raise TokenError("bad hex colour: " + text)
    rgb = [int(h[i:i + 2], 16) / 255.0 for i in (0, 2, 4)]
    alpha = int(h[6:8], 16) / 255.0 if len(h) == 8 else 1.0
    return rgb, alpha


def to_rgba(value):
    """Return ([r, g, b] in 0..1 sRGB, alpha)."""
    if isinstance(value, str):
        return parse_hex(value)
    if isinstance(value, dict):
        alpha = float(value.get("alpha", 1.0))
        space = value.get("colorSpace")
        comps = value.get("components")
        if space == "srgb" and isinstance(comps, list) and len(comps) == 3 \
                and all(isinstance(c, (int, float)) for c in comps):
            return [float(c) for c in comps], alpha
        if isinstance(value.get("hex"), str):
            rgb, _ = parse_hex(value["hex"])
            return rgb, alpha
        raise TokenError("unsupported colour (need srgb components or hex): "
                         + json.dumps(value))
    raise TokenError("unsupported colour value: " + repr(value))


def composite(fg, alpha, bg):
    return [alpha * f + (1 - alpha) * b for f, b in zip(fg, bg)]


def luminance(rgb):
    def lin(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    r, g, b = (lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(fg_rgb, bg_rgb):
    l1, l2 = sorted((luminance(fg_rgb), luminance(bg_rgb)), reverse=True)
    return (l1 + 0.05) / (l2 + 0.05)


def check(fg_val, bg_val):
    bg, bg_alpha = to_rgba(bg_val)
    if bg_alpha < 1:
        # Background transparency depends on what sits under it; assume white.
        bg = composite(bg, bg_alpha, [1.0, 1.0, 1.0])
    fg, fg_alpha = to_rgba(fg_val)
    if fg_alpha < 1:
        fg = composite(fg, fg_alpha, bg)
    return ratio(fg, bg)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--tokens", help="DTCG token file (.tokens / .json)")
    ap.add_argument("--pairs", help="JSON list of {fg, bg, kind|min}")
    ap.add_argument("--pair", nargs=2, metavar=("FG", "BG"),
                    help="check two hex colours directly")
    ap.add_argument("--min", type=float, default=4.5,
                    help="minimum ratio for --pair (default 4.5)")
    args = ap.parse_args(argv)

    try:
        if args.pair:
            r = check(args.pair[0], args.pair[1])
            ok = r >= args.min
            print("%-6s %6.2f:1 (min %.1f)  %s on %s" % (
                "PASS" if ok else "FAIL", r, args.min, args.pair[0], args.pair[1]))
            return 0 if ok else 1
        if not (args.tokens and args.pairs):
            ap.error("give --pair FG BG, or both --tokens and --pairs")
        with open(args.tokens, encoding="utf-8") as f:
            tree = json.load(f)
        with open(args.pairs, encoding="utf-8") as f:
            pairs = json.load(f)
    except (OSError, ValueError, TokenError) as e:
        print("error: %s" % e, file=sys.stderr)
        return 2

    failures = 0
    for p in pairs:
        try:
            need = float(p.get("min", THRESHOLDS.get(p.get("kind", "text"), 4.5)))
            r = check(resolve(tree, p["fg"]), resolve(tree, p["bg"]))
        except (KeyError, TokenError, ValueError) as e:
            print("ERROR  %s" % e)
            failures += 1
            continue
        ok = r >= need
        failures += 0 if ok else 1
        print("%-6s %6.2f:1 (min %.1f, %s)  %s on %s" % (
            "PASS" if ok else "FAIL", r, need, p.get("kind", "custom"),
            p["fg"], p["bg"]))
    print("\n%d pair(s), %d failing" % (len(pairs), failures))
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
