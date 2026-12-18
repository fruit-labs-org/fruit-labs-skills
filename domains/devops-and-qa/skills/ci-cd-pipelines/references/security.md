# Pipeline security

## Threat model in one table
| Threat | Example | Control |
|---|---|---|
| Compromised third-party action | A tag is re-pointed to malicious code | Pin full SHAs. Org policy: allow-list actions and require SHA pinning. Dependabot for updates. |
| Untrusted PR code with secrets | `pull_request_target` + checkout of the PR head | Use `pull_request` (no secrets for forks). Privileged follow-ups via `workflow_run` that only read artifacts as data. |
| Script injection | `${{ github.event.issue.title }}` inside `run:` | Pass it through `env:` and quote it. Avoid evaluating untrusted strings. |
| Over-privileged token | Default write `GITHUB_TOKEN` | `permissions: {}` at the top, grant per job. Set the org/repo default to read-only. |
| Long-lived cloud keys leaked | Keys in secrets for years, printed in a debug log | OIDC with short-lived credentials, scoped trust (repo + environment), and no `set -x` around secrets. |
| Cache or artifact poisoning | PR builds write caches that main restores | Separate cache keys per trust level. Don't restore PR-written caches in release jobs. |
| Self-hosted runner takeover | A public repo PR runs on your box | No self-hosted runners for public repos. Use ephemeral runners (one job, then destroy), isolated networks and no standing credentials. |
| Dependency confusion or typosquat | A new package with a similar name | Lockfiles with integrity, `npm ci`, scoped registries, review new dependencies. |
| Unsigned or unknown artifacts | A user can't verify the download | Checksums plus build provenance attestations (SLSA-style). Verify with `gh attestation verify`. |

## OIDC trust policy essentials
- **Audience:** the cloud's expected audience (for AWS, `sts.amazonaws.com`).
- **Subject:** pin it to `repo:<org>/<repo>:environment:production` (or `:ref:refs/heads/main`). Never use `repo:<org>/*` wildcards for production roles.
- **Role permissions:** only what the deploy needs, for example writing one bucket and invalidating one distribution.

## Review checklist for an existing repo
- [ ] `grep -rn 'pull_request_target' .github/workflows`: each hit is reviewed and never checks out the PR head with secrets.
- [ ] `grep -rnE '\$\{\{ *github\.event\.(issue|pull_request|comment|head_commit|review)' .github/workflows`: none inside `run:`.
- [ ] `grep -rn 'permissions' .github/workflows`: every workflow has a top-level block.
- [ ] All `uses:` are SHA-pinned. Dependabot `github-actions` is enabled.
- [ ] The secrets list was reviewed: unused ones deleted, cloud keys replaced by OIDC, environment-scoped where possible.
- [ ] Branch protection or rulesets: required checks, required review, no force-push on `main`.
- [ ] Secret scanning and push protection are on (GitHub), and dependency alerts are on.

## Flaky tests policy
- Fail the build on any flaky test, but quarantine known flakes (a tag or a separate job) with an issue, an owner and a deadline.
- Track the flake rate. Never add blanket retries to the whole suite.
