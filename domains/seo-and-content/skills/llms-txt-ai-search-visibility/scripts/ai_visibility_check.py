#!/usr/bin/env python3
"""AI-search visibility helper for LOCAL files. Standard library only; no network.

Subcommands:
  robots <robots.txt> [--path /blog/]   Report, per known AI/search user-agent token,
                                        whether the path is allowed (longest-match rule,
                                        * and $ wildcards, like Google's parser).
  llms <llms.txt>                       Lint an llms.txt against the llmstxt.org format:
                                        H1 first, optional blockquote, H2 sections with
                                        markdown link lists.

Exit: 0 ok, 1 issues found (llms) / 0 always for robots report, 2 read error.
The bot table reflects vendor docs checked 2026-12-18; vendors change tokens, re-check.
"""
import argparse
import re
import sys

# token -> (vendor, purpose, robots.txt note)
BOTS = [
    ("Googlebot", "Google", "Search crawling; AI Overviews/AI Mode draw on the Search index", ""),
    ("Google-Extended", "Google", "Control token: training/grounding of certain Gemini/Vertex products; no effect on Search", "no own HTTP UA"),
    ("GPTBot", "OpenAI", "Training of foundation models", ""),
    ("OAI-SearchBot", "OpenAI", "Appearing in ChatGPT search answers", ""),
    ("ChatGPT-User", "OpenAI", "User-initiated fetches in ChatGPT", "robots.txt may not apply"),
    ("ClaudeBot", "Anthropic", "Training", ""),
    ("Claude-SearchBot", "Anthropic", "Search result quality for Claude", ""),
    ("Claude-User", "Anthropic", "User-initiated fetches in Claude", ""),
    ("PerplexityBot", "Perplexity", "Perplexity search index (not training, per vendor)", ""),
    ("Perplexity-User", "Perplexity", "User-initiated fetches", "generally ignores robots.txt"),
    ("Applebot", "Apple", "Spotlight, Siri, Safari search", ""),
    ("Applebot-Extended", "Apple", "Control token: Apple generative model training; does not crawl", "no own crawler"),
    ("Bingbot", "Microsoft", "Bing search (also used by Microsoft AI experiences; check Microsoft docs)", "unverified scope"),
    ("CCBot", "Common Crawl", "Open web corpus used by many model trainers", "unverified this session"),
]


def parse_robots(text):
    groups, cur_agents, cur_rules, last_was_agent = [], [], [], False
    for raw in text.splitlines():
        line = raw.split("#", 1)[0].strip()
        if not line or ":" not in line:
            continue
        key, val = [x.strip() for x in line.split(":", 1)]
        key = key.lower()
        if key == "user-agent":
            if not last_was_agent and (cur_agents or cur_rules):
                groups.append((cur_agents, cur_rules))
                cur_agents, cur_rules = [], []
            cur_agents.append(val.lower())
            last_was_agent = True
        elif key in ("allow", "disallow"):
            cur_rules.append((key, val))
            last_was_agent = False
        else:
            last_was_agent = False
    if cur_agents or cur_rules:
        groups.append((cur_agents, cur_rules))
    return groups


def rules_for(groups, token):
    token = token.lower()
    exact = [r for agents, rules in groups if token in agents for r in rules]
    if any(token in agents for agents, _ in groups):
        return exact, token
    star = [r for agents, rules in groups if "*" in agents for r in rules]
    return star, "*" if any("*" in a for a, _ in groups) else "(none)"


def pattern_to_re(p):
    anchored = p.endswith("$")
    body = re.escape(p[:-1] if anchored else p).replace(r"\*", ".*")
    return re.compile("^" + body + ("$" if anchored else ""))


def allowed(rules, path):
    best = None  # (length, is_allow)
    for kind, pat in rules:
        if kind == "disallow" and pat == "":
            continue  # empty Disallow = allow all
        if pattern_to_re(pat).match(path):
            cand = (len(pat), kind == "allow")
            if best is None or cand[0] > best[0] or (cand[0] == best[0] and cand[1]):
                best = cand
    return True if best is None else best[1]


def cmd_robots(path, test_path):
    with open(path, encoding="utf-8", errors="replace") as fh:
        groups = parse_robots(fh.read())
    print(f"robots.txt: {path} · test path: {test_path}")
    print(f"{'token':18} {'vendor':12} {'group':18} {'result':8} purpose / note")
    for token, vendor, purpose, note in BOTS:
        rules, group = rules_for(groups, token)
        res = "ALLOW" if allowed(rules, test_path) else "BLOCK"
        extra = f" [{note}]" if note else ""
        print(f"{token:18} {vendor:12} {group:18} {res:8} {purpose}{extra}")
    print("\nReminder: robots.txt is a request, not access control; blocking a search token can remove you from that engine's answers.")
    return 0


def cmd_llms(path):
    with open(path, encoding="utf-8") as fh:
        lines = fh.read().splitlines()
    issues, notes = [], []
    content = [l for l in lines if l.strip()]
    if not content or not content[0].startswith("# "):
        issues.append("first non-empty line must be an H1 ('# Site or project name') — the only required section")
    else:
        notes.append(f"H1: {content[0][2:].strip()!r}")
    if sum(1 for l in lines if re.match(r"^# ", l)) > 1:
        issues.append("more than one H1")
    if any(l.startswith("> ") for l in content[:4]):
        notes.append("summary blockquote present")
    else:
        notes.append("no summary blockquote (optional, recommended)")
    h2 = [l for l in lines if l.startswith("## ")]
    notes.append(f"{len(h2)} H2 sections: {[h[3:] for h in h2]}")
    in_h2, links, bad = False, 0, []
    for i, l in enumerate(lines, 1):
        if l.startswith("## "):
            in_h2 = True
            continue
        if in_h2 and re.match(r"^\s*[-*] ", l):
            if re.match(r"^\s*[-*] \[[^\]]+\]\([^)\s]+\)(\s*:\s*.*)?$", l):
                links += 1
            else:
                bad.append(i)
    notes.append(f"{links} file-list links")
    if bad:
        issues.append(f"list items not in '- [name](url): notes' form on lines {bad[:10]}")
    if h2 and links == 0:
        issues.append("H2 sections contain no links")
    size = sum(len(l) + 1 for l in lines)
    if size > 50_000:
        issues.append(f"{size} bytes: llms.txt should stay compact; move detail to linked .md files")
    for n in notes:
        print(f"[OK ] {n}")
    for x in issues:
        print(f"[FIX] {x}")
    print("Note: Google Search ignores llms.txt; no major AI search engine has documented using it for ranking (as of 2026-12-18).")
    return 1 if issues else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("robots")
    r.add_argument("file")
    r.add_argument("--path", default="/")
    l = sub.add_parser("llms")
    l.add_argument("file")
    a = ap.parse_args()
    try:
        if a.cmd == "robots":
            return cmd_robots(a.file, a.path)
        return cmd_llms(a.file)
    except OSError as e:
        print(f"ERROR: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
