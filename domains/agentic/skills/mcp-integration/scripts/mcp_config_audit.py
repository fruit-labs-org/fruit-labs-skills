#!/usr/bin/env python3
"""mcp_config_audit.py - read-only audit of MCP client config files.

Understands the JSON "mcpServers" shape (Claude Code .mcp.json / ~/.claude.json,
Claude Desktop claude_desktop_config.json, Cursor .cursor/mcp.json) and the Codex TOML
shape ([mcp_servers.<name>] in .codex/config.toml). Python 3.8+, standard library only.

Usage:
  python3 mcp_config_audit.py <config-file> [<config-file> ...] [--json]

Findings (HIGH makes the exit code 1):
  HIGH  literal secret in env / headers / url / args (use ${VAR}, ${env:VAR}, env_vars,
        bearer_token_env_var or OAuth instead)
  HIGH  remote url over plain http:// that is not loopback
  MED   npx/uvx/pipx package without a pinned version (supply-chain drift)
  MED   server bound to 0.0.0.0 in args (exposes a local server to the network)
  MED   filesystem-style server given a home-root or "/" path (too broad)
  LOW   no tool allow/deny list configured (Codex enabled_tools / disabled_tools)
  INFO  server count (each enabled server costs context unless the client defers tools)

It never prints a secret value: only the key name and the first 3 characters.
Exit: 0 = no HIGH findings, 1 = HIGH findings, 2 = usage or parse error.
"""
import json
import os
import re
import sys

SECRETISH_KEY = re.compile(r"(key|token|secret|passw|auth|bearer|cookie|credential)", re.I)
REF = re.compile(r"\$\{[^}]+\}|\$[A-Z_][A-Z0-9_]*|%[A-Z_]+%")
TOKEN_SHAPES = re.compile(
    r"(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{30,}|github_pat_|xox[baprs]-|AKIA[0-9A-Z]{16}"
    r"|AIza[0-9A-Za-z_-]{30,}|glpat-|eyJ[A-Za-z0-9_-]{10,}\.)")
LOOPBACK = re.compile(r"^https?://(localhost|127\.0\.0\.1|\[::1\])(:\d+)?(/|$)")
RUNNERS = ("npx", "uvx", "pipx", "bunx", "pnpx")


def mask(v):
    return (v[:3] + "****") if v else "****"


def looks_literal_secret(key, val):
    if not isinstance(val, str) or not val.strip():
        return False
    if REF.search(val):
        return False
    if TOKEN_SHAPES.search(val):
        return True
    if key and SECRETISH_KEY.search(key) and len(val) >= 12 and " " not in val.strip()[7:]:
        return True
    if key and key.lower() == "authorization" and not REF.search(val):
        return True
    return False


def audit_server(name, s, findings):
    def add(level, msg):
        findings.append({"level": level, "server": name, "finding": msg})

    cmd = s.get("command") or ""
    args = [str(a) for a in (s.get("args") or [])]
    url = s.get("url") or s.get("serverUrl") or ""
    for k, v in (s.get("env") or {}).items():
        if looks_literal_secret(k, v):
            add("HIGH", "literal secret in env %s=%s" % (k, mask(v)))
    headers = dict(s.get("headers") or {})
    headers.update(s.get("http_headers") or {})
    for k, v in headers.items():
        if looks_literal_secret(k, v):
            add("HIGH", "literal secret in header %s: %s" % (k, mask(v)))
    for a in args:
        if TOKEN_SHAPES.search(a) and not REF.search(a):
            add("HIGH", "token-shaped literal in args: %s" % mask(a))
    if url:
        if TOKEN_SHAPES.search(url) or re.search(r"[?&](api_?key|token|key)=[^&$]{8,}", url, re.I):
            add("HIGH", "secret embedded in url query")
        if url.startswith("http://") and not LOOPBACK.match(url):
            add("HIGH", "remote url over plain http: %s" % url.split("?")[0])
        if s.get("type") == "sse" or s.get("transport") == "sse" or url.rstrip("/").endswith("/sse"):
            add("LOW", "uses the deprecated HTTP+SSE transport; prefer Streamable HTTP if the server offers it")
    base = os.path.basename(cmd)
    if base in RUNNERS or (base in ("cmd", "cmd.exe") and any(a in RUNNERS for a in args)):
        pkgs = [a for a in args if not a.startswith("-") and a not in RUNNERS and a not in ("/c", "/C")]
        if pkgs:
            pkg = pkgs[0]
            pinned = re.search(r"@\d", pkg) or re.search(r"==\d", pkg)
            if not pinned:
                add("MED", "package '%s' is not pinned to a version (e.g. %s@1.2.3)" % (pkg, pkg.split("@latest")[0]))
            elif pkg.endswith("@latest"):
                add("MED", "package '%s' floats on @latest" % pkg)
    if any(a in ("0.0.0.0", "--host=0.0.0.0") for a in args) or "0.0.0.0" in " ".join(args):
        add("MED", "binds 0.0.0.0; bind 127.0.0.1 for local servers")
    if "filesystem" in (name + " " + " ".join(args)).lower():
        for a in args:
            norm = os.path.normpath(os.path.expanduser(a.replace("\\", "/")))
            if a.startswith(("/", "~", "C:")) and norm.strip("/").count("/") <= 1:
                add("MED", "filesystem server granted a whole home or root folder; grant project folders only")
                break
    if s.get("enabled") is False or s.get("disabled") is True:
        add("INFO", "disabled (good: costs no context)")


def parse_codex_toml(text):
    """Tiny reader for [mcp_servers.<name>] tables: strings, string arrays, inline tables, bools."""
    servers, cur, sub = {}, None, None
    for raw in text.splitlines():
        line = raw.split(" #")[0].strip()
        if not line or line.startswith("#"):
            continue
        m = re.match(r"^\[mcp_servers\.([A-Za-z0-9_-]+|\"[^\"]+\")(\.([A-Za-z_]+))?\]$", line)
        if m:
            cur = m.group(1).strip('"')
            servers.setdefault(cur, {})
            sub = m.group(3)
            if sub:
                servers[cur].setdefault(sub, {})
            continue
        if line.startswith("["):
            cur = sub = None
            continue
        if cur is None:
            continue
        kv = re.match(r"^([A-Za-z0-9_\"-]+)\s*=\s*(.+)$", line)
        if not kv:
            continue
        k, v = kv.group(1).strip('"'), kv.group(2).strip()
        if v.startswith("{"):
            val = dict(re.findall(r"\"?([A-Za-z0-9_-]+)\"?\s*=\s*\"([^\"]*)\"", v))
        elif v.startswith("["):
            val = re.findall(r"\"([^\"]*)\"", v)
        elif v in ("true", "false"):
            val = v == "true"
        else:
            val = v.strip('"')
        (servers[cur][sub] if sub else servers[cur])[k] = val
    return servers


def load(path):
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if path.endswith(".toml"):
        return parse_codex_toml(text), "codex-toml"
    data = json.loads(text)
    servers = dict(data.get("mcpServers") or {})
    # ~/.claude.json keeps local-scope servers per project path
    for proj, pdata in (data.get("projects") or {}).items():
        for n, s in ((pdata or {}).get("mcpServers") or {}).items():
            servers["%s (project-local)" % n] = s
    return servers, "json"


def main(argv):
    as_json = "--json" in argv
    files = [a for a in argv if a != "--json"]
    if not files or files[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    report, high = [], 0
    for p in files:
        try:
            servers, kind = load(p)
        except (OSError, ValueError) as e:
            print("cannot read %s: %s" % (p, e), file=sys.stderr)
            return 2
        findings = []
        for name, s in servers.items():
            if isinstance(s, dict):
                audit_server(name, s, findings)
                if kind == "codex-toml" and not (s.get("enabled_tools") or s.get("disabled_tools")):
                    findings.append({"level": "LOW", "server": name,
                                     "finding": "no enabled_tools/disabled_tools list; consider denying write tools"})
        enabled = [n for n, s in servers.items() if isinstance(s, dict) and s.get("enabled") is not False and not s.get("disabled")]
        findings.append({"level": "INFO", "server": "*", "finding": "%d server(s) configured, %d enabled" % (len(servers), len(enabled))})
        high += sum(1 for f in findings if f["level"] == "HIGH")
        report.append({"file": p, "format": kind, "findings": findings})
    if as_json:
        print(json.dumps({"files": report, "high_count": high}, indent=2))
    else:
        order = {"HIGH": 0, "MED": 1, "LOW": 2, "INFO": 3}
        for r in report:
            print("== %s (%s)" % (r["file"], r["format"]))
            for f in sorted(r["findings"], key=lambda x: order[x["level"]]):
                print("  %-4s %-22s %s" % (f["level"], f["server"][:22], f["finding"]))
        print("\n%d HIGH finding(s)" % high)
    return 1 if high else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
