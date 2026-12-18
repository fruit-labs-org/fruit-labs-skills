---
name: ci-cd-pipelines
description: Design, build and harden CI/CD pipelines, mainly GitHub Actions with GitLab CI equivalents. It covers fast lint, test and build on every pull request, caching, matrices, preview deploys, gated production deploys with environments and approvals, OIDC to the cloud instead of stored keys, SHA-pinned actions, least-privilege tokens, supply-chain provenance, release tagging and rollback. Use when the user says "set up CI", "GitHub Actions", "pipeline", "auto deploy on push", "CI is slow", "flaky CI", "secure our workflows", "release workflow", "CD to Cloudflare/AWS/VPS", or "DORA metrics".
license: MIT
metadata:
  author: Fruit Labs
  domain: devops-and-qa
  level: starter
  version: 1.0.0
  last_verified: 2026-12-18
---

# CI/CD pipelines

You get a pipeline that tells a developer within minutes whether a change is safe, and that deploys the same tested artifact through preview, staging and production with a gate and a one-command rollback. It holds no long-lived cloud keys and treats third-party actions as code you depend on. It follows GitHub's secure-use guidance (SHA pinning, least-privilege `GITHUB_TOKEN`, OIDC) and is measured with the DORA delivery metrics.

## Intake

1. **Which CI host?** GitHub Actions or GitLab CI. Default: whatever hosts the repo.
2. **What are the stack, the test command and the build output?** Default: detect them from `package.json`, `pyproject.toml`, `go.mod` or the `Dockerfile`.
3. **Where does it deploy, and to how many environments?** Default: preview per PR, production on `main`, with a manual approval for production.
4. **Is the repo public, or does it accept fork PRs?** Default: assume fork PRs are possible, so no secrets in PR workflows.
5. **What's the release style?** Continuous deploy from `main`, or tagged releases (`vX.Y.Z`). Default: continuous for web apps, tags for libraries and apps people download.
6. **Are there constraints?** Runner OS needs (macOS or Windows builds), GPU, or a self-hosted runner. Default: GitHub-hosted Linux runners.

## Output levels

- **quick:** one `ci.yml` with lint, test and build on PR and push, a cache, and `permissions: {}` at the top.
- **standard (default):** quick, plus a matrix where it matters, concurrency cancel, preview deploys, a production deploy job behind an `environment` with approval, OIDC or scoped tokens, SHA-pinned actions with Dependabot, and a rollback documented and tested.
- **detailed:** standard, plus reusable workflows, test sharding, flaky-test quarantine, build provenance attestations, SBOM, dependency and secret scanning, and a release workflow.
- **expert:** detailed, plus org policies (allowed actions, SHA pinning enforced), self-hosted runner hardening, a DORA metrics dashboard, and progressive delivery (canary or percentage rollouts).
- **Audience:**
  - `beginner`: annotated YAML
  - `pro`: YAML and a diff
  - `client-ready`: a pipeline diagram and a runbook

## Workflow

1. **Make it run locally first.** CI should call the same scripts a developer runs (`npm run lint`, `npm test`, `npm run build`, or `make check`). Keep logic in scripts, not in YAML.
2. **The PR workflow (`.github/workflows/ci.yml`)** from `references/github-actions-templates.md`:
   - Triggers: `pull_request` and `push` to `main`.
   - `permissions: {}` at the top, and `contents: read` per job.
   - `concurrency: { group: ci-${{ github.ref }}, cancel-in-progress: true }`.
   - Steps: checkout (`persist-credentials: false`), set up the runtime with the built-in cache, `npm ci`, lint, typecheck, test, build, then upload the build artifact.
   - Target under 10 minutes. Over that, add caching, sharding, and path filters.
3. **Pin every third-party action to a full commit SHA**, with the version as a comment (`uses: owner/action@<40-char-sha> # v4.2.0`). Add `.github/dependabot.yml` for `github-actions` so the pins get update PRs.
4. **Secrets and identity:**
   - Use cloud OIDC (`permissions: id-token: write` on the deploy job only) with a trust policy limited to this repo plus the branch or environment.
   - Where OIDC isn't available, use **environment secrets** scoped to the deploy environment, such as `CLOUDFLARE_API_TOKEN` with a minimal scope.
   - Never print secrets, and never pass them to fork PR runs.
5. **Deploy jobs:**
   - Build once, then deploy the **same artifact** everywhere. Don't rebuild per environment.
   - Preview: deploy per PR and comment the URL.
   - Production: `environment: production` with required reviewers and a branch restriction, `needs:` the CI job, and a smoke test after the deploy that fails the job.
   - Rollback: a `workflow_dispatch` input to redeploy a previous version or tag. Test it once.
6. **Dangerous patterns to avoid** (`references/security.md`):
   - `pull_request_target` combined with checking out PR code
   - `${{ github.event.* }}` expanded directly inside `run:` (script injection). Pass it through `env:` instead.
   - `write-all` permissions
   - unpinned actions
   - self-hosted runners on public repos
7. **Releases:** a tag `vX.Y.Z` triggers the build, tests, artifacts with checksums, a build provenance attestation (`actions/attest-build-provenance`), a GitHub Release with notes, then the deploy or publish.
8. **Measure:** track deployment frequency, lead time for changes, change failure rate and failed-deployment recovery time. DORA added rework rate as a fifth metric in 2025. Use the metrics for team reflection, not targets.

## Quality bar

- [ ] CI runs the same scripts as local development, and a clean clone passes.
- [ ] `permissions: {}` at the workflow level, and minimal permissions per job.
- [ ] Every third-party action is pinned to a full SHA with a version comment, and Dependabot (`github-actions`) is enabled.
- [ ] No long-lived cloud keys where OIDC is available. The OIDC trust is scoped to the repo and the environment or branch.
- [ ] Secrets are environment-scoped and unavailable to fork PRs. No `pull_request_target` with a PR checkout.
- [ ] Untrusted inputs reach `run:` only through `env:` variables.
- [ ] `concurrency` is set. PR feedback takes 10 minutes or less (or the reason is documented).
- [ ] Production deploy uses a protected environment with reviewers, `needs` CI, deploys the same artifact as tested, and runs a smoke test after the deploy.
- [ ] Rollback exists as a one-click or one-command path and was tested once.
- [ ] Releases include checksums and provenance (detailed+).
- [ ] The pipeline docs are in `AGENTS.md`: how to run checks locally, how to deploy, how to roll back.

## Common mistakes

| Failure | Why | Fix |
|---|---|---|
| A compromised third-party action steals secrets | Tag pinning (`@v4`): tags are mutable | Pin to the SHA, add Dependabot, and allow-list actions at the org level. |
| A fork PR exfiltrates tokens | `pull_request_target` plus a checkout of the PR head | Use `pull_request` for untrusted code. Split privileged work into a `workflow_run` that only reads artifacts. |
| Script injection through a PR title or branch name | `run: echo "${{ github.event.pull_request.title }}"` | Use `env: TITLE: ${{ … }}` and then `"$TITLE"`. |
| 30-minute CI that everyone ignores | No cache, everything serial, tests run for docs-only changes | Use the setup-* cache, matrix or sharding, `paths-ignore` for docs, and cancel superseded runs. |
| "Works in CI, broken in prod" | Rebuilding per environment with different env vars | Build once, promote the artifact, and inject runtime config at deploy. |
| A flaky test retried until green | Treating the symptom | Quarantine it with an issue and an owner, and fix the root cause (see `debugging-root-cause`). |
| Deploy succeeded but the site is broken | No post-deploy check | Run a smoke test against the live URL that fails the job, with an automatic or one-click rollback. |
| Cloud keys in repo secrets for years | OIDC skipped as "complex" | Use OIDC with a role scoped to the repo and environment, and delete the old keys. |
| Deploying to the wrong account | The token can reach many accounts or zones | Scope tokens to one account or zone, and print the identity (non-secret) at the start of the job. |

## Verify before done

- Show a green run link or log for a PR (with its duration) and for a `main` deploy.
- Show a red run caused deliberately by a failing test, proving the gate blocks.
- `grep -nE 'uses: [^@]+@(v?[0-9]|main|master)' .github/workflows/*.yml` returns nothing, so every action is SHA-pinned (local `./` actions excepted).
- Show the workflow-level `permissions:` block, the environment protection screenshot or settings, and a tested rollback run.

## Handover

- `.github/workflows/ci.yml`, `deploy.yml`, `release.yml` (as needed) and `.github/dependabot.yml`.
- `AGENTS.md` sections: "Checks" (local commands), "Deploy", "Rollback", "Secrets" (names only), "Environments".
- The cloud OIDC trust policy or the token scopes, documented by name and permission.

## Examples

1. "Set up GitHub Actions for our Next.js app: tests on PRs, deploy to Cloudflare on merge." → A CI workflow plus a deploy job to a protected environment with a scoped `CLOUDFLARE_API_TOKEN`, preview URLs, a smoke test and a rollback dispatch.
2. "Our CI takes 25 minutes, make it faster." → The agent profiles the steps and adds caching, sharding, path filters and concurrency, and reports before/after times.
3. "Audit our workflows for security." → SHA pins, permissions, a `pull_request_target` review, injection fixes, an OIDC migration plan, and Dependabot. Delivered with a findings table.
4. "Release workflow: tag → build binaries for 3 OSes → GitHub Release with checksums." → A matrix build, artifacts, `SHA256SUMS`, a provenance attestation, and release notes.

## References

- `references/github-actions-templates.md`: CI, deploy and release YAML, a GitLab equivalent, and the Dependabot config.
- `references/security.md`: the threat model, dangerous triggers, OIDC, runner hardening, supply chain.
- `references/sources.md`: the sources.
