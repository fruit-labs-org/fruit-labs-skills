#!/usr/bin/env python3
"""lint_skill.py - validate a skill folder against the Fruit Labs AUTHORING contract.

Read-only. Python 3.8+, standard library only (no PyYAML needed).

Usage:
  python3 lint_skill.py <skill-dir> [<skill-dir> ...]
  python3 lint_skill.py --all <repo-root>        # every domains/*/skills/*
  python3 lint_skill.py --json <skill-dir>       # machine-readable output

Exit codes: 0 = no errors (warnings allowed), 1 = at least one error, 2 = usage error.

Checks (ERROR unless marked WARN):
  - SKILL.md exists and starts with a YAML frontmatter block (--- ... ---)
  - keys: name, description, license, metadata.{author, domain, level, version, last_verified}
  - name == folder name, kebab-case, <= 64 chars, no '--'; WARN on reserved words
  - description 200-900 chars, no XML tags; WARN if not third person
  - license == MIT (WARN otherwise); level in {proven, starter}; version x.y.z;
    last_verified YYYY-MM-DD; WARN if metadata.domain != parent domain folder
  - SKILL.md <= 300 lines
  - one '# Title' H1, then the 9 required '## ' sections in order
  - Examples section has >= 3 list items (WARN)
  - references/sources.md exists and contains >= 1 http(s) URL
  - every references/... path named in SKILL.md exists (scripts/, examples/, assets/: WARN)
  - privacy (WARN): home paths, private IPv4, email addresses
"""
import json
import os
import re
import sys

REQUIRED_SECTIONS = [
    "Intake",
    "Output levels",
    "Workflow",
    "Quality bar",
    "Common mistakes",
    "Verify before done",
    "Handover",
    "Examples",
    "References",
]
META_KEYS = ["author", "domain", "level", "version", "last_verified"]
MAX_LINES = 300          # AUTHORING.md limit (the open standard allows 500)
DESC_MIN, DESC_MAX = 200, 900  # AUTHORING.md range (the open standard caps at 1024)
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
PRIVACY_PATTERNS = [
    ("home path", re.compile(r"/(Users|home)/[A-Za-z][A-Za-z0-9._-]*/")),
    ("private IPv4", re.compile(r"\b(10\.\d{1,3}|192\.168|172\.(1[6-9]|2\d|3[01]))\.\d{1,3}\.\d{1,3}\b")),
    ("email", re.compile(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b")),
]
ALLOWED_EMAIL_HOSTS = ("example.com", "example.org", "anthropic.com")


def unquote(v):
    v = v.strip()
    if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'":
        return v[1:-1]
    return v


def parse_frontmatter(lines):
    """Minimal YAML subset: top-level scalars, one nested map level, block scalars (> and |)."""
    if not lines or lines[0].strip() != "---":
        return None, 0, "SKILL.md must start with '---' (YAML frontmatter)"
    end = None
    for i in range(1, len(lines)):
        if lines[i].strip() == "---":
            end = i
            break
    if end is None:
        return None, 0, "frontmatter is not closed with '---'"
    data, parent, i = {}, None, 1
    while i < end:
        raw = lines[i].rstrip("\n")
        if not raw.strip() or raw.lstrip().startswith("#"):
            i += 1
            continue
        indent = len(raw) - len(raw.lstrip(" "))
        m = re.match(r"^\s*([A-Za-z0-9_-]+):\s*(.*)$", raw)
        if not m:
            return None, end, "cannot parse frontmatter line %d: %r" % (i + 1, raw)
        key, val = m.group(1), m.group(2)
        target = data if indent == 0 else (data.get(parent) if isinstance(data.get(parent), dict) else None)
        if target is None:
            return None, end, "unexpected indentation on frontmatter line %d" % (i + 1)
        if val in (">", "|", ">-", "|-", ">+", "|+"):
            block, j = [], i + 1
            while j < end and (lines[j].strip() == "" or len(lines[j]) - len(lines[j].lstrip(" ")) > indent):
                block.append(lines[j].strip())
                j += 1
            joiner = " " if val.startswith(">") else "\n"
            target[key] = joiner.join(b for b in block if b) if joiner == " " else "\n".join(block).strip()
            i = j
            continue
        if indent == 0 and val.startswith("{"):
            try:
                data[key] = json.loads(val)  # flow-style map, e.g. metadata: {"a": "b"}
            except ValueError:
                data[key] = unquote(val)
            parent = None
            i += 1
            continue
        if val == "" and indent == 0:
            data[key] = {}
            parent = key
        else:
            target[key] = unquote(val)
            if indent == 0:
                parent = None
        i += 1
    return data, end, None


def lint(skill_dir):
    errors, warnings = [], []
    skill_dir = os.path.abspath(skill_dir.rstrip("/"))
    folder = os.path.basename(skill_dir)
    path = os.path.join(skill_dir, "SKILL.md")
    result = {"skill": folder, "path": skill_dir, "errors": errors, "warnings": warnings}
    if not os.path.isfile(path):
        errors.append("SKILL.md not found")
        return result
    with open(path, encoding="utf-8") as f:
        lines = f.readlines()
    text = "".join(lines)
    fm, fm_end, err = parse_frontmatter(lines)
    if err:
        errors.append(err)
        fm = {}

    # --- frontmatter keys ---
    for k in ("name", "description", "license", "metadata"):
        if k not in fm:
            errors.append("frontmatter key missing: %s" % k)
    meta = fm.get("metadata") if isinstance(fm.get("metadata"), dict) else {}
    if "metadata" in fm and not isinstance(fm.get("metadata"), dict):
        errors.append("metadata must be a nested map")
    for k in META_KEYS:
        if k not in meta:
            errors.append("metadata key missing: %s" % k)

    name = fm.get("name", "")
    if name:
        if name != folder:
            errors.append("name '%s' != folder '%s'" % (name, folder))
        if not NAME_RE.match(name):
            errors.append("name '%s' is not kebab-case (a-z, 0-9, single hyphens)" % name)
        if len(name) > 64:
            errors.append("name longer than 64 chars")
        if re.search(r"anthropic|claude", name):
            warnings.append("name contains a reserved word (anthropic/claude); some platforms reject it")

    desc = fm.get("description", "")
    if desc:
        n = len(desc)
        if not DESC_MIN <= n <= DESC_MAX:
            errors.append("description is %d chars (must be %d-%d)" % (n, DESC_MIN, DESC_MAX))
        if re.search(r"<[A-Za-z/][^>]*>", desc):
            errors.append("description contains an XML/HTML tag")
        if re.match(r"^\s*(I|I'm|We|You)\b", desc) or re.search(r"\bI can\b|\bI will\b", desc):
            warnings.append("description should be third person ('Builds...', 'Use when...')")
        if not re.search(r"\b(use (it )?when|use for|use whenever|when the user)\b", desc, re.I):
            warnings.append("description has no 'Use when ...' trigger clause")

    if fm.get("license") and fm.get("license") != "MIT":
        warnings.append("license is '%s' (house style is MIT)" % fm.get("license"))
    lvl = meta.get("level")
    if lvl and lvl not in ("proven", "starter"):
        errors.append("metadata.level must be proven|starter, got '%s'" % lvl)
    ver = meta.get("version")
    if ver and not re.match(r"^\d+\.\d+\.\d+$", ver):
        errors.append("metadata.version must be x.y.z, got '%s'" % ver)
    lv = meta.get("last_verified")
    if lv and not re.match(r"^\d{4}-\d{2}-\d{2}$", lv):
        errors.append("metadata.last_verified must be YYYY-MM-DD, got '%s'" % lv)
    parts = skill_dir.split(os.sep)
    if len(parts) >= 3 and parts[-2] == "skills" and meta.get("domain") and meta.get("domain") != parts[-3]:
        warnings.append("metadata.domain '%s' != domain folder '%s'" % (meta.get("domain"), parts[-3]))

    # --- size ---
    if len(lines) > MAX_LINES:
        errors.append("SKILL.md has %d lines (max %d)" % (len(lines), MAX_LINES))

    # --- sections ---
    body = lines[fm_end + 1:] if fm_end else lines
    in_code = False
    h1, h2 = [], []
    for ln in body:
        if ln.lstrip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        if ln.startswith("# "):
            h1.append(ln[2:].strip())
        elif ln.startswith("## "):
            h2.append(ln[3:].strip())
    if len(h1) != 1:
        errors.append("expected exactly one '# Title' H1, found %d" % len(h1))
    pos = -1
    for sec in REQUIRED_SECTIONS:
        if sec not in h2:
            errors.append("section missing: '## %s'" % sec)
            continue
        idx = h2.index(sec)
        if idx < pos:
            errors.append("section out of order: '## %s'" % sec)
        pos = max(pos, idx)
    extra = [h for h in h2 if h not in REQUIRED_SECTIONS]
    if extra:
        warnings.append("extra H2 sections (move to H3 or references/): %s" % ", ".join(extra))

    # --- examples count ---
    if "Examples" in h2:
        m = re.search(r"^## Examples\s*$(.*?)(^## |\Z)", text, re.M | re.S)
        items = re.findall(r"^(\d+\.|[-*]) ", m.group(1), re.M) if m else []
        if len(items) < 3:
            warnings.append("Examples has %d list items (want >= 3)" % len(items))

    # --- references ---
    src = os.path.join(skill_dir, "references", "sources.md")
    if not os.path.isfile(src):
        errors.append("references/sources.md not found")
    else:
        with open(src, encoding="utf-8") as f:
            if not re.search(r"https?://", f.read()):
                errors.append("references/sources.md has no http(s) URL")
    path_rx = r"(?<![\w./-])((?:\.\./[A-Za-z0-9_.-]+/)*(?:references|scripts|examples|assets)/[A-Za-z0-9_./-]+[A-Za-z0-9_])"
    for rel in sorted(set(re.findall(path_rx, text))):
        if "<" in rel or "*" in rel:
            continue
        if not os.path.exists(os.path.join(skill_dir, rel)):
            if rel.split("/")[-2:][0] == "references" or rel.startswith("references/"):
                errors.append("SKILL.md names '%s' but it does not exist" % rel)
            else:  # scripts/ examples/ assets/ may name files in the user's project
                warnings.append("SKILL.md names '%s' but it is not in the skill (fine if it means a project file)" % rel)

    # --- privacy (whole skill folder, text files only) ---
    for root, _dirs, files in os.walk(skill_dir):
        for fn in files:
            if not fn.endswith((".md", ".py", ".sh", ".txt", ".json", ".yaml", ".yml", ".toml")):
                continue
            fp = os.path.join(root, fn)
            try:
                with open(fp, encoding="utf-8") as f:
                    content = f.read()
            except (UnicodeDecodeError, OSError):
                continue
            for label, rx in PRIVACY_PATTERNS:
                for hit in rx.finditer(content):
                    s = hit.group(0)
                    if label == "email" and s.lower().endswith(ALLOWED_EMAIL_HOSTS):
                        continue
                    warnings.append("privacy: %s in %s: %s" % (label, os.path.relpath(fp, skill_dir), s[:40]))
                    break
    return result


def main(argv):
    as_json = "--json" in argv
    args = [a for a in argv if a != "--json"]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    targets = []
    if args[0] == "--all":
        if len(args) != 2:
            print("usage: lint_skill.py --all <repo-root>", file=sys.stderr)
            return 2
        droot = os.path.join(args[1], "domains")
        for d in sorted(os.listdir(droot)) if os.path.isdir(droot) else []:
            sk = os.path.join(droot, d, "skills")
            if os.path.isdir(sk):
                targets += [os.path.join(sk, s) for s in sorted(os.listdir(sk)) if os.path.isdir(os.path.join(sk, s))]
    else:
        targets = args
    if not targets:
        print("no skill folders found", file=sys.stderr)
        return 2
    results = [lint(t) for t in targets]
    n_err = sum(len(r["errors"]) for r in results)
    if as_json:
        print(json.dumps({"skills": results, "error_count": n_err,
                          "warning_count": sum(len(r["warnings"]) for r in results)}, indent=2))
    else:
        for r in results:
            status = "FAIL" if r["errors"] else ("WARN" if r["warnings"] else "OK")
            print("%-4s %s" % (status, r["skill"]))
            for e in r["errors"]:
                print("  ERROR  " + e)
            for w in r["warnings"]:
                print("  WARN   " + w)
        print("\n%d skill(s), %d error(s), %d warning(s)" % (
            len(results), n_err, sum(len(r["warnings"]) for r in results)))
    return 1 if n_err else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
