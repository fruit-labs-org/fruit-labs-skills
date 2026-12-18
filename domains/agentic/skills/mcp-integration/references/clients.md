# MCP client configuration (checked 2026-12-18)

Client docs move fast. Re-check the source page before you rely on a flag. Paths use `~` for the user's home folder.

## Contents
- Claude Code
- Claude Desktop
- Codex (CLI and IDE)
- Cursor
- Protocol versions and transports

## Claude Code

**Add**
```bash
# Remote, Streamable HTTP (recommended). OAuth: run /mcp in a session, or:
claude mcp add --transport http <name> https://host/mcp
claude mcp login <name>                 # OAuth from the shell (--no-browser prints a URL)

# Remote with a static header (token from the environment, not literal)
claude mcp add --transport http <name> https://host/mcp --header "Authorization: Bearer ${API_TOKEN}"

# Local stdio: options BEFORE the name; everything after -- goes to the server untouched
claude mcp add --transport stdio --env KEY=value <name> -- npx -y <package>@<version>

# Raw JSON (also the only way to add a WebSocket entry)
claude mcp add-json <name> '{"type":"http","url":"https://host/mcp"}'

# Import servers already configured in Claude Desktop
claude mcp add-from-claude-desktop
```
- `--transport` / `-t`: `http`, `sse` (deprecated), `stdio`. `--env` / `-e` takes several `KEY=value` pairs, so the name must not come directly after it.
- `--scope` / `-s`: `local` (default; stored in `~/.claude.json` under the project path), `project` (`.mcp.json` at the repo root, shared via git), `user` (`~/.claude.json`, all projects).
- OAuth extras: `--callback-port <port>` for a fixed redirect; `--client-id` and `--client-secret` (masked prompt) for servers without dynamic registration.

**Manage**: `claude mcp list`, `claude mcp get <name>`, `claude mcp remove <name>`, `/mcp` (status, OAuth, per-project on/off toggle). Removing deletes the local token but does **not** revoke it: run `claude mcp logout <name>` first.

**Env expansion in `.mcp.json`**: `${VAR}` and `${VAR:-default}` in `command`, `args`, `env`, `url`, `headers`. An empty variable counts as set (the default is not used).
```json
{
  "mcpServers": {
    "api": {
      "type": "http",
      "url": "${API_BASE_URL:-https://api.example.com}/mcp",
      "headers": { "Authorization": "Bearer ${API_KEY}" }
    }
  }
}
```

**Context and limits**
- Tool search: `ENABLE_TOOL_SEARCH=auto` (threshold mode: deferred once tool definitions reach 10 % of the context window), `auto:N` (custom %), `false` (load everything upfront). Per server `"alwaysLoad": true` forces upfront loading; use it sparingly.
- Output: `MAX_MCP_OUTPUT_TOKENS` (default 25,000; a warning appears above 10,000). Large text results (over 50,000 characters) are saved to a file instead of entering context.
- Timeouts: `MCP_TIMEOUT` (startup, also per-request for HTTP; default 60 s), `MCP_TOOL_TIMEOUT` (tool run), per-server `"timeout"` in `.mcp.json`.
- Tool names over 128 characters are dropped; tool names look like `mcp__<server>__<tool>`.

**Permissions** (settings.json `permissions.allow|ask|deny`)
- `mcp__<server>` or `mcp__<server>__*` = every tool of that server; `mcp__<server>__<tool>` = one tool. Allow globs need the literal `mcp__<server>__` prefix (e.g. `mcp__github__get_*`).
- Order is deny → ask → allow; the first match wins and a narrow allow cannot override a broad deny.
- Server names with `.` or spaces become `_`. Claude.ai connectors appear as `mcp__claude_ai_<server>__<tool>`.
- Organisation control: `managed-mcp.json`, `allowedMcpServers`, `deniedMcpServers` in managed settings.

## Claude Desktop

- Settings → Developer → **Edit Config** opens `claude_desktop_config.json`:
  - macOS `~/Library/Application Support/Claude/claude_desktop_config.json`
  - Windows `%APPDATA%\Claude\claude_desktop_config.json`
  - Linux `~/.config/Claude/claude_desktop_config.json`
- Shape: `{"mcpServers": {"<name>": {"command": "...", "args": [...], "env": {...}}}}`. Use absolute paths. Quit and restart the app fully after edits.
- Logs: macOS `~/Library/Logs/Claude`, Windows `%APPDATA%\Claude\logs`, Linux `~/.config/Claude/logs`. `mcp.log` = connection events; `mcp-server-<name>.log` = that server's stderr.
- Windows: if logs show `${APPDATA}` in a path, add the expanded `APPDATA` value to the server's `env`.

## Codex (CLI and IDE extension)

- Config: `~/.codex/config.toml`; project `.codex/config.toml` (trusted projects only).
- Add: `codex mcp add <name> --env VAR1=VALUE1 -- <stdio command>`; OAuth: `codex mcp login <name>` (`--no-browser` available).
```toml
[mcp_servers.docs]                       # stdio
command = "npx"
args = ["-y", "docs-mcp@1.0.0"]
env_vars = ["DOCS_TOKEN"]                # forward from the shell, no literal value
enabled_tools = ["search", "read"]       # allow list
startup_timeout_sec = 10                 # default 10
tool_timeout_sec = 60                    # default 60

[mcp_servers.tracker]                    # Streamable HTTP
url = "https://tracker.example.com/mcp"
bearer_token_env_var = "TRACKER_TOKEN"
disabled_tools = ["delete_issue"]        # applied after enabled_tools
enabled = false                          # keep it off until needed
```
Other keys: `env` (literal map; avoid for secrets), `cwd`, `http_headers` (static), `env_http_headers` (header → env var name), `auth` (`oauth` default).

## Cursor

- Project `.cursor/mcp.json`; global `~/.cursor/mcp.json`. Same `mcpServers` shape.
- stdio fields: `type`, `command`, `args`, `env`, `envFile` (stdio only). Remote: `url`, `headers`, optional `auth` object (`CLIENT_ID`, `CLIENT_SECRET`, `scopes`) for providers without dynamic registration.
- Interpolation: `${env:NAME}`, `${userHome}`, `${workspaceFolder}`, `${workspaceFolderBasename}`, `${pathSeparator}` in `command`, `args`, `env`, `url`, `headers`.
- Tool calls ask for approval by default; keep it on for write tools. During the 2026-12 check the Cursor docs URL redirected to a rebranded docs host; confirm the current page before quoting it.

## Protocol versions and transports

- Current MCP revision: **2026-07-28**. It made the protocol stateless: no `initialize` handshake, no `Mcp-Session-Id`, a mandatory `server/discover` RPC, `subscriptions/listen` for change notifications, and no SSE resumability. Roots, Sampling and Logging are deprecated, and so is OAuth Dynamic Client Registration (Client ID Metadata Documents are preferred).
- Previous revision **2025-11-25** (handshake-based) is still widely deployed. Clients and servers may support both. On HTTP the version travels in the `MCP-Protocol-Version` header.
- Transports in both: **stdio** and **Streamable HTTP**. HTTP+SSE (2024-11-05) is deprecated.
