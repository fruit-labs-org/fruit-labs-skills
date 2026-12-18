#!/usr/bin/env python3
"""On-page SEO checker for LOCAL HTML files. Standard library only.

Reads saved HTML (view-source, a build output, or `curl -o page.html` you ran
yourself). It never fetches URLs and never writes files.

Usage:
  python3 onpage_check.py page.html [more.html ...]
  python3 onpage_check.py --json page.html

Exit code: 0 = no FAIL items, 1 = at least one FAIL, 2 = usage/read error.

Length guidance is heuristic: Google truncates titles and snippets by pixel
width, not characters, and may rewrite both. Treat WARN as "look at it".
"""
import argparse
import json
import re
import sys
from html.parser import HTMLParser

TITLE_WARN_MIN, TITLE_WARN_MAX = 15, 65
DESC_WARN_MIN, DESC_WARN_MAX = 70, 165
HREFLANG_RE = re.compile(r"^(x-default|[a-z]{2,3}(-[A-Za-z]{4})?(-([A-Za-z]{2}|[0-9]{3}))?)$", re.I)
BAD_REGIONS = {"uk", "eu", "un"}  # reserved/invalid ISO 3166-1 alpha-2 for hreflang


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title_parts, self.in_title, self.title_count = [], False, 0
        self.metas, self.links, self.headings = [], [], []
        self.html_lang = None
        self.jsonld_blocks, self._in_jsonld, self._buf = [], False, []
        self._heading_tag, self._heading_buf = None, []
        self.imgs_total, self.imgs_no_alt = 0, 0
        self.anchors, self.anchor_texts = [], []
        self._in_a, self._a_buf = False, []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or "") for k, v in attrs}
        if tag == "html":
            self.html_lang = a.get("lang")
        elif tag == "title":
            self.in_title, self.title_count = True, self.title_count + 1
        elif tag == "meta":
            self.metas.append(a)
        elif tag == "link":
            self.links.append(a)
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self._in_jsonld, self._buf = True, []
        elif tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
            self._heading_tag, self._heading_buf = tag, []
        elif tag == "img":
            self.imgs_total += 1
            if "alt" not in a:
                self.imgs_no_alt += 1
        elif tag == "a":
            self.anchors.append(a)
            self._in_a, self._a_buf = True, []

    def handle_endtag(self, tag):
        if tag == "title":
            self.in_title = False
        elif tag == "script" and self._in_jsonld:
            self.jsonld_blocks.append("".join(self._buf))
            self._in_jsonld = False
        elif tag == "a" and self._in_a:
            self.anchor_texts.append(" ".join("".join(self._a_buf).split()))
            self._in_a = False
        elif tag == self._heading_tag:
            self.headings.append((tag, " ".join("".join(self._heading_buf).split())))
            self._heading_tag = None

    def handle_data(self, data):
        if self.in_title:
            self.title_parts.append(data)
        if self._in_jsonld:
            self._buf.append(data)
        if self._heading_tag:
            self._heading_buf.append(data)
        if self._in_a:
            self._a_buf.append(data)


def jsonld_types(obj):
    out = []
    if isinstance(obj, list):
        for o in obj:
            out += jsonld_types(o)
    elif isinstance(obj, dict):
        t = obj.get("@type")
        if t:
            out += t if isinstance(t, list) else [t]
        if "@graph" in obj:
            out += jsonld_types(obj["@graph"])
    return out


def check(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as fh:
            html = fh.read()
    except OSError as e:
        return {"file": path, "error": str(e)}
    p = PageParser()
    p.feed(html)
    res = []  # (level, item, detail)

    def add(level, item, detail):
        res.append({"level": level, "item": item, "detail": detail})

    title = " ".join("".join(p.title_parts).split())
    if p.title_count == 0 or not title:
        add("FAIL", "title", "missing or empty <title>")
    else:
        lvl = "OK" if TITLE_WARN_MIN <= len(title) <= TITLE_WARN_MAX else "WARN"
        add(lvl, "title", f"{len(title)} chars: {title!r}")
        if p.title_count > 1:
            add("WARN", "title", f"{p.title_count} <title> elements")

    metas = {m.get("name", "").lower(): m.get("content", "") for m in p.metas if m.get("name")}
    desc = metas.get("description")
    if desc is None:
        add("WARN", "meta description", "missing (Google will build a snippet from page text)")
    else:
        d = " ".join(desc.split())
        lvl = "OK" if DESC_WARN_MIN <= len(d) <= DESC_WARN_MAX else "WARN"
        add(lvl, "meta description", f"{len(d)} chars")

    robots = (metas.get("robots", "") + "," + metas.get("googlebot", "")).lower()
    if "noindex" in robots:
        add("FAIL", "robots meta", f"noindex present: {robots.strip(',')!r} (intended?)")
    elif robots.strip(","):
        add("OK", "robots meta", robots.strip(","))

    if "viewport" not in metas:
        add("WARN", "viewport", "no meta viewport (mobile rendering)")
    add("OK" if p.html_lang else "WARN", "html lang", p.html_lang or "missing lang attribute (accessibility, WCAG 3.1.1)")

    h1s = [t for tag, t in p.headings if tag == "h1"]
    if not h1s:
        add("WARN", "h1", "no <h1>")
    elif len(h1s) > 1:
        add("WARN", "h1", f"{len(h1s)} <h1> elements: {h1s[:3]}")
    else:
        add("OK", "h1", repr(h1s[0]))
    levels = [int(tag[1]) for tag, _ in p.headings]
    skips = [f"h{a}->h{b}" for a, b in zip(levels, levels[1:]) if b > a + 1]
    if skips:
        add("WARN", "heading order", "skipped levels: " + ", ".join(skips[:5]))

    canon = [l for l in p.links if "canonical" in l.get("rel", "").lower().split()]
    if not canon:
        add("WARN", "canonical", "no rel=canonical")
    elif len(canon) > 1:
        add("FAIL", "canonical", f"{len(canon)} canonical tags (Google may ignore all)")
    else:
        href = canon[0].get("href", "")
        lvl = "OK" if href.startswith(("https://", "http://")) else "WARN"
        add(lvl, "canonical", href or "(empty href)")

    alts = [l for l in p.links if "alternate" in l.get("rel", "").lower().split() and l.get("hreflang")]
    if alts:
        codes = [l["hreflang"] for l in alts]
        bad = [c for c in codes if not HREFLANG_RE.match(c) or (c.count("-") and c.split("-")[-1].lower() in BAD_REGIONS)]
        if bad:
            add("FAIL", "hreflang", f"invalid codes: {sorted(set(bad))}")
        rel = [l.get("href", "") for l in alts if not l.get("href", "").startswith(("https://", "http://"))]
        if rel:
            add("FAIL", "hreflang", f"hrefs must be fully qualified: {rel[:3]}")
        dupes = sorted({c for c in codes if codes.count(c) > 1})
        if dupes:
            add("WARN", "hreflang", f"duplicate codes: {dupes}")
        if canon and canon[0].get("href") not in [l.get("href") for l in alts]:
            add("WARN", "hreflang", "no self-referencing entry matching the canonical URL")
        if "x-default" not in [c.lower() for c in codes]:
            add("WARN", "hreflang", "no x-default (optional, useful for selectors/redirecting home pages)")
        add("OK", "hreflang", f"{len(codes)} alternates; return links must be checked on every target page")

    for i, block in enumerate(p.jsonld_blocks, 1):
        try:
            data = json.loads(block)
            add("OK", f"json-ld #{i}", "types: " + (", ".join(map(str, jsonld_types(data))) or "(none)"))
            if any(str(t) in ("FAQPage", "HowTo") for t in jsonld_types(data)):
                add("WARN", f"json-ld #{i}", "FAQPage/HowTo no longer produce Google rich results; keep only if useful elsewhere")
        except json.JSONDecodeError as e:
            add("FAIL", f"json-ld #{i}", f"invalid JSON: {e}")

    if p.imgs_total:
        lvl = "OK" if p.imgs_no_alt == 0 else "WARN"
        add(lvl, "img alt", f"{p.imgs_no_alt}/{p.imgs_total} images without alt attribute")

    generic = {"click here", "read more", "here", "more", "learn more", "link"}
    links = [a for a in p.anchors if a.get("href")]
    add("OK", "links", f"{len(links)} links with href")
    vague = [t for t in p.anchor_texts if t.lower() in generic]
    if vague:
        add("WARN", "anchor text", f"{len(vague)} generic anchors (e.g. {vague[0]!r}); describe the target")
    return {"file": path, "results": res}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    args = ap.parse_args()
    reports = [check(f) for f in args.files]
    failed = any(r.get("error") for r in reports)
    if args.json:
        print(json.dumps(reports, indent=2, ensure_ascii=False))
    for r in reports:
        if r.get("error"):
            print(f"ERROR {r['file']}: {r['error']}", file=sys.stderr)
            continue
        if not args.json:
            print(f"== {r['file']}")
            for x in r["results"]:
                print(f"  [{x['level']:4}] {x['item']}: {x['detail']}")
    if failed:
        return 2
    return 1 if any(x["level"] == "FAIL" for r in reports for x in r.get("results", [])) else 0


if __name__ == "__main__":
    sys.exit(main())
