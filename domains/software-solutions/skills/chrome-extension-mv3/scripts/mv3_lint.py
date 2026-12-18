#!/usr/bin/env python3
"""Pre-submission lint for a Chrome Manifest V3 extension folder.

Read-only: it never modifies files. Usage:
    python3 mv3_lint.py /path/to/extension

Checks (heuristics, not a replacement for store review):
  - manifest_version == 3, name/version/description present, description <= 132 chars
  - background uses service_worker (not persistent pages / scripts)
  - broad host access (<all_urls>, *://*/*, http(s)://*/*) flagged for justification
  - high-risk permissions flagged
  - CSP relaxations that break MV3 rules (unsafe-eval, remote script hosts)
  - remotely hosted code: <script src="http...">, import()/importScripts of http URLs,
    eval / new Function in packaged JS
  - icons 16/32/48/128 declared and files exist
Exit code 1 if any ERROR, else 0.
"""
import json
import re
import sys
from pathlib import Path

BROAD_HOSTS = {"<all_urls>", "*://*/*", "http://*/*", "https://*/*"}
HIGH_RISK = {
    "debugger", "webRequestBlocking", "proxy", "nativeMessaging", "cookies",
    "history", "management", "privacy", "clipboardRead", "desktopCapture",
    "tabCapture", "declarativeNetRequestFeedback", "downloads", "scripting",
    "webNavigation", "tabs",
}
REMOTE_SCRIPT = re.compile(r"<script[^>]+src=[\"']https?://", re.I)
REMOTE_IMPORT = re.compile(r"(importScripts|import)\s*\(\s*[\"']https?://", re.I)
EVAL_USE = re.compile(r"\beval\s*\(|\bnew\s+Function\s*\(")


def main(root: Path) -> int:
    errors, warns = [], []
    mpath = root / "manifest.json"
    if not mpath.is_file():
        print(f"ERROR: no manifest.json in {root}")
        return 1
    try:
        m = json.loads(mpath.read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        print(f"ERROR: manifest.json is not valid JSON: {e}")
        return 1

    if m.get("manifest_version") != 3:
        errors.append("manifest_version must be 3")
    for key in ("name", "version", "description"):
        if not m.get(key):
            errors.append(f"missing '{key}'")
    if len(m.get("description", "")) > 132:
        errors.append("description longer than 132 characters")

    bg = m.get("background", {})
    if "scripts" in bg or "page" in bg or bg.get("persistent"):
        warns.append("background.scripts/page is Firefox-style; Chrome MV3 needs background.service_worker")
    if bg and "service_worker" not in bg and "scripts" not in bg:
        errors.append("background declared without service_worker")

    hosts = set(m.get("host_permissions", []))
    for cs in m.get("content_scripts", []):
        hosts.update(cs.get("matches", []))
    broad = hosts & BROAD_HOSTS
    if broad:
        warns.append(f"broad host access {sorted(broad)}: justify it or use activeTab / optional_host_permissions")

    perms = set(m.get("permissions", []))
    risky = sorted(perms & HIGH_RISK)
    if risky:
        warns.append(f"permissions needing a written justification in the dashboard: {risky}")
    if "webRequestBlocking" in perms:
        errors.append("webRequestBlocking is not available to normal MV3 extensions; use declarativeNetRequest")

    csp = m.get("content_security_policy", {})
    if isinstance(csp, str):
        errors.append("content_security_policy must be an object in MV3 (extension_pages / sandbox)")
    else:
        ep = csp.get("extension_pages", "")
        if "unsafe-eval" in ep:
            errors.append("extension_pages CSP cannot contain 'unsafe-eval'")
        if re.search(r"script-src[^;]*https?://", ep):
            errors.append("extension_pages CSP allows remote script hosts (remotely hosted code)")

    for size in ("16", "32", "48", "128"):
        icon = m.get("icons", {}).get(size)
        if not icon:
            warns.append(f"icons.{size} not declared")
        elif not (root / icon).is_file():
            errors.append(f"icon file missing: {icon}")

    for f in root.rglob("*"):
        if not f.is_file() or "node_modules" in f.parts:
            continue
        if f.suffix not in {".js", ".mjs", ".html"}:
            continue
        text = f.read_text(encoding="utf-8", errors="ignore")
        rel = f.relative_to(root)
        if REMOTE_SCRIPT.search(text) or REMOTE_IMPORT.search(text):
            errors.append(f"remote code reference in {rel}")
        if f.suffix != ".html" and EVAL_USE.search(text):
            warns.append(f"eval/new Function in {rel} (blocked by MV3 CSP outside sandbox pages)")

    for e in errors:
        print(f"ERROR: {e}")
    for w in warns:
        print(f"WARN:  {w}")
    print(f"\n{len(errors)} error(s), {len(warns)} warning(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(Path(sys.argv[1]).resolve()))
