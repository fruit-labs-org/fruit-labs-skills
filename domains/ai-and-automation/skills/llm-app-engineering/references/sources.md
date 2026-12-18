# Sources (checked 2026-12-18)

## MCP
- Specification changelog, 2026-07-28 (key changes since 2025-11-25): https://modelcontextprotocol.io/specification/latest/changelog
- Security Best Practices (2026-07-28): https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
- Streamable HTTP transport: https://modelcontextprotocol.io/specification/latest/basic/transports/streamable-http
- Deprecated features registry: https://modelcontextprotocol.io/specification/2026-07-28/deprecated

## Claude platform (via the Claude platform docs tool)
- Prompt caching (cache_control, automatic caching, 5-minute and 1-hour TTLs): https://platform.claude.com/docs/en/build-with-claude/prompt-caching
- Cache diagnostics: https://platform.claude.com/docs/en/build-with-claude/cache-diagnostics
- Batch processing (limits, 24 h expiry, 29-day results, custom_id rules): https://platform.claude.com/docs/en/build-with-claude/batch-processing
- Models overview (current IDs): https://platform.claude.com/docs/en/models/overview

## Security
- OWASP Top 10 for LLM Applications 2025: https://genai.owasp.org/llm-top-10/
- RFC 9207 OAuth Authorization Server Issuer Identification: https://datatracker.ietf.org/doc/html/rfc9207
- JSON Schema 2020-12: https://json-schema.org/draft/2020-12

## Unverified / omitted
- Per-model minimum cacheable prompt length and all prices: omitted. Read the provider docs.
- Other providers' caching and batch specifics: not verified here. Check each provider's docs.
- LLM-as-judge bias list: well-documented in the research literature but not tied to a single official standard. Treat it as practitioner guidance and verify on your own data.
