#!/usr/bin/env python3
"""Read-only static scan of an Electron or Tauri project for risky settings.

Usage: desktop_security_scan.py /path/to/project [--json]

It's a heuristic grep, not a full audit: it flags lines to review by hand.
Exit code 1 if any HIGH finding, else 0. Changes nothing.
"""
import json
import os
import re
import sys

SKIP_DIRS = {"node_modules", ".git", "dist", "build", "out", "target", "release", ".next", "coverage"}
CODE_EXT = {".js", ".mjs", ".cjs", ".ts", ".mts", ".cts", ".jsx", ".tsx"}

RULES = [
    # (severity, id, regex, message, extensions or None for code files)
    ("HIGH", "electron-node-integration", r"nodeIntegration\s*:\s*true", "nodeIntegration enabled: XSS becomes code execution", CODE_EXT),
    ("HIGH", "electron-context-isolation-off", r"contextIsolation\s*:\s*false", "contextIsolation disabled", CODE_EXT),
    ("HIGH", "electron-sandbox-off", r"sandbox\s*:\s*false", "renderer sandbox disabled", CODE_EXT),
    ("HIGH", "electron-websecurity-off", r"webSecurity\s*:\s*false", "webSecurity disabled", CODE_EXT),
    ("HIGH", "electron-insecure-content", r"allowRunningInsecureContent\s*:\s*true", "insecure content allowed", CODE_EXT),
    ("HIGH", "electron-expose-ipcrenderer", r"exposeInMainWorld\([^)]*\bipcRenderer\b\s*[,)]", "whole ipcRenderer exposed to the page", CODE_EXT),
    ("MED", "electron-blink-features", r"enableBlinkFeatures|experimentalFeatures\s*:\s*true", "experimental/Blink features enabled", CODE_EXT),
    ("MED", "electron-open-external", r"shell\.openExternal\(", "openExternal: make sure the URL is validated (https only)", CODE_EXT),
    ("MED", "electron-remote-module", r"@electron/remote|enableRemoteModule", "remote module in use", CODE_EXT),
    ("MED", "electron-webview-popups", r"allowpopups", "webview allowpopups", CODE_EXT | {".html"}),
    ("LOW", "electron-file-protocol", r"loadURL\(\s*[`'\"]file://", "file:// loading; prefer a custom protocol", CODE_EXT),
    ("HIGH", "tauri-csp-null", r"\"csp\"\s*:\s*null", "Tauri CSP disabled", {".json"}),
    ("HIGH", "tauri-insecure-updater", r"dangerousInsecureTransportProtocol\"?\s*:\s*true", "updater allows non-HTTPS", {".json", ".toml"}),
    ("MED", "tauri-broad-fs-scope", r"\"path\"\s*:\s*\"\$HOME/\*\*\"|\"\*\*\"", "very broad file-system scope", {".json"}),
    ("MED", "tauri-remote-urls", r"\"remote\"\s*:\s*\{", "capability grants IPC to remote URLs", {".json"}),
    ("MED", "tauri-shell-open-all", r"shell:allow-execute|shell:allow-spawn", "shell execute/spawn permission granted", {".json"}),
    ("HIGH", "secret-in-repo", r"(?i)(sk_live_[0-9a-z]{8,}|-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----)", "looks like a secret or private key", None),
]

COMPILED = [(s, i, re.compile(r), m, e) for s, i, r, m, e in RULES]


def walk(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = [d for d in dirnames if d not in SKIP_DIRS]
        for f in filenames:
            yield os.path.join(dirpath, f)


def scan(root):
    findings = []
    for path in walk(root):
        ext = os.path.splitext(path)[1].lower()
        try:
            if os.path.getsize(path) > 2_000_000:
                continue
            with open(path, encoding="utf-8", errors="ignore") as fh:
                lines = fh.readlines()
        except OSError:
            continue
        for n, line in enumerate(lines, 1):
            for sev, rid, rx, msg, exts in COMPILED:
                if exts is not None and ext not in exts:
                    continue
                if exts is None and ext in {".png", ".jpg", ".ico", ".icns", ".woff", ".woff2"}:
                    continue
                if rx.search(line):
                    findings.append({"severity": sev, "rule": rid, "file": os.path.relpath(path, root), "line": n, "message": msg})
    return findings


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    if len(args) != 1 or not os.path.isdir(args[0]):
        print(__doc__, file=sys.stderr)
        return 2
    root = args[0]
    findings = scan(root)
    order = {"HIGH": 0, "MED": 1, "LOW": 2}
    findings.sort(key=lambda f: (order[f["severity"]], f["file"], f["line"]))
    if "--json" in sys.argv:
        print(json.dumps(findings, indent=2))
    else:
        for f in findings:
            print(f"[{f['severity']}] {f['file']}:{f['line']} {f['rule']}: {f['message']}")
        counts = {k: sum(1 for f in findings if f["severity"] == k) for k in order}
        print(f"\nHIGH {counts['HIGH']}  MED {counts['MED']}  LOW {counts['LOW']}")
        print("Heuristic scan only: review each finding and the full checklist in references/security.md.")
    return 1 if any(f["severity"] == "HIGH" for f in findings) else 0


if __name__ == "__main__":
    sys.exit(main())
