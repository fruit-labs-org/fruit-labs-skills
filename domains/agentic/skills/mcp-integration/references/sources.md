# Sources (checked 2026-12-18)

## MCP specification
- Versioning (current revision 2026-07-28): https://modelcontextprotocol.io/specification/versioning
- Key changes 2026-07-28 vs 2025-11-25 (stateless, `server/discover`, deprecations): https://modelcontextprotocol.io/specification/2026-07-28/changelog
- Transports, rev. 2025-11-25 (stdio, Streamable HTTP, Origin/localhost/auth warning): https://modelcontextprotocol.io/specification/2025-11-25/basic/transports
- Security Best Practices, rev. 2025-11-25: https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices
- Connect local servers (Claude Desktop config paths, logs, version pinning): https://modelcontextprotocol.io/docs/develop/connect-local-servers
- MCP Registry: https://registry.modelcontextprotocol.io/

## Clients
- Claude Code MCP (add, scopes, OAuth, env expansion, tool search, output limits): https://code.claude.com/docs/en/mcp
- Claude Code permissions (MCP rule syntax, deny → ask → allow): https://code.claude.com/docs/en/permissions
- Claude Code managed MCP (allow/deny lists): https://code.claude.com/docs/en/managed-mcp
- Codex MCP (config.toml keys, `codex mcp add`, `codex mcp login`): https://developers.openai.com/codex/mcp (redirected during the check to https://learn.chatgpt.com/docs/extend/mcp?surface=cli)
- Cursor MCP (`.cursor/mcp.json`, `${env:NAME}`, OAuth): https://cursor.com/docs/context/mcp (redirected during the check to a rebranded docs host; confirm before quoting)

## Risk frameworks
- OWASP Top 10 for LLM Applications 2025: https://genai.owasp.org/llm-top-10/
- OWASP Top 10 for Agentic Applications for 2026 (published 2025-12-09): https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- OWASP agentic Top 10 item list (ASI01–ASI10): https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/
- NIST AI Risk Management Framework: https://www.nist.gov/itl/ai-risk-management-framework
- OAuth 2.0 Security Best Current Practice (RFC 9700): https://datatracker.ietf.org/doc/html/rfc9700

## Not verified
- Exact Cursor behaviour after its docs moved hosts; re-check `.cursor/mcp.json` keys in the current product docs.
- Claude Desktop UI labels change between releases; the config file path is the stable reference.
