# Sources (checked 2026-12-18)

## Risk frameworks
- OWASP Top 10 for LLM Applications 2025 (LLM01–LLM10): https://genai.owasp.org/llm-top-10/
- OWASP Top 10 for Agentic Applications for 2026, released 2025-12-09: https://genai.owasp.org/resource/owasp-top-10-for-agentic-applications-for-2026/
- OWASP announcement with the ASI01–ASI10 list: https://genai.owasp.org/2025/12/09/owasp-top-10-for-agentic-applications-the-benchmark-for-agentic-security-in-the-age-of-autonomous-ai/
- NIST AI Risk Management Framework (AI RMF 1.0, NIST AI 100-1): https://www.nist.gov/itl/ai-risk-management-framework
- NIST AI 600-1, Generative AI Profile: https://doi.org/10.6028/NIST.AI.600-1

## Agent tooling
- Claude Code permissions (deny → ask → allow, `Read(./.env)` deny rules, hooks do not bypass deny): https://code.claude.com/docs/en/permissions
- MCP Security Best Practices (local server compromise, scope minimization): https://modelcontextprotocol.io/specification/2025-11-25/basic/security_best_practices

## Git and tools used in the workflow
- `git merge-file` (three-way file merge): https://git-scm.com/docs/git-merge-file
- `git push --dry-run` and push options: https://git-scm.com/docs/git-push
- Gitleaks (full secret scanner, for CI): https://github.com/gitleaks/gitleaks
- GitHub: removing sensitive data from a repository: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository

## Proven practice
- Rules on previews, numbered backups, deletion and symlinks, vendor merges, local demo before deploy, bullet deploy reports and one-take paid generation come from anonymised production work by the Fruit Labs team (not public).

## Not verified
- Exact token formats change; `secret_scan.sh` patterns cover common shapes only and are not a substitute for a maintained scanner.
- NIST's AI RMF page lists a newer draft revision (December 2026); its content was not reviewed for this skill.
