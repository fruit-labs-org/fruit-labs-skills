# Templates

`<sha>` means a full 40-character commit SHA of the action release you reviewed. Look it up on the action's releases page and keep the tag as a comment. Never copy SHAs from a blog.

## CI on pull requests (Node example)
```yaml
name: ci
on:
  pull_request:
  push:
    branches: [main]
permissions: {}                      # nothing by default
concurrency:
  group: ci-${{ github.ref }}
  cancel-in-progress: true
jobs:
  check:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    timeout-minutes: 15
    steps:
      - uses: actions/checkout@<sha> # vX.Y.Z
        with:
          persist-credentials: false
      - uses: actions/setup-node@<sha> # vX.Y.Z
        with:
          node-version-file: .nvmrc
          cache: npm
      - run: npm ci
      - run: npm run lint
      - run: npm test -- --reporter=default
      - run: npm run build
      - uses: actions/upload-artifact@<sha> # vX.Y.Z
        with:
          name: dist
          path: dist/
          retention-days: 7
```
- **Python:** `actions/setup-python` with `cache: pip`, then `pip install -r requirements.txt` or `uv sync --frozen`, then `ruff check`, then `pytest -q`.
- **Docker image:** `docker/setup-buildx-action` plus `docker/build-push-action` with `cache-from/cache-to: type=gha`.
- **Matrix:** `strategy: { fail-fast: false, matrix: { os: [ubuntu-latest, windows-latest, macos-latest] } }`. Use it only where the platforms really differ.
- **Docs-only changes:** `paths-ignore: ['**.md', 'docs/**']`. A required check that is skipped can block merges, so use a no-op "always" job or branch-protection rules that allow it.

## Deploy (build once, promote the artifact)
```yaml
name: deploy
on:
  workflow_run:
    workflows: [ci]
    types: [completed]
    branches: [main]
  workflow_dispatch:
    inputs:
      ref: { description: "Commit or tag to (re)deploy", required: false }
permissions: {}
concurrency: { group: deploy-production, cancel-in-progress: false }
jobs:
  production:
    if: ${{ github.event_name == 'workflow_dispatch' || github.event.workflow_run.conclusion == 'success' }}
    runs-on: ubuntu-latest
    environment: production          # protected: required reviewers, main only
    permissions:
      contents: read
      actions: read                  # to download the CI artifact
      id-token: write                # only if this job uses cloud OIDC
    steps:
      # Download the exact artifact CI built (actions/download-artifact with run-id + github-token),
      # or rebuild from inputs.ref for rollbacks if no artifact is kept.
      - run: echo "deploy step for your platform"
      - name: Smoke test
        env: { URL: "https://<domain>/health" }
        run: curl -fsS --retry 5 --retry-delay 5 "$URL"
```
- **Cloudflare Workers:** `npx wrangler deploy` with `CLOUDFLARE_API_TOKEN` and `CLOUDFLARE_ACCOUNT_ID` as **environment secrets**. Scope the token to edit Workers on one account only.
- **AWS:** `aws-actions/configure-aws-credentials` with `role-to-assume` (OIDC). The trust policy restricts `token.actions.githubusercontent.com:sub` to `repo:<org>/<repo>:environment:production`.
- **VPS / Coolify:** trigger the platform's deploy webhook with a token in an environment secret, or `ssh` with a deploy-only key restricted to one command (`command=` in `authorized_keys`).
- **Rollback:** run `workflow_dispatch` with `ref` set to the previous tag. Test it once and record the time it took.

## Release on tag
```yaml
on: { push: { tags: ['v*.*.*'] } }
permissions: {}
jobs:
  release:
    runs-on: ubuntu-latest
    permissions:
      contents: write          # create the release
      id-token: write          # attestations
      attestations: write
    steps:
      - uses: actions/checkout@<sha> # vX.Y.Z
        with: { persist-credentials: false }
      - run: make dist && (cd dist && sha256sum * > SHA256SUMS)
      - uses: actions/attest-build-provenance@<sha> # vX.Y.Z
        with: { subject-path: 'dist/*' }
      - env: { GH_TOKEN: "${{ github.token }}", TAG: "${{ github.ref_name }}" }
        run: gh release create "$TAG" dist/* --generate-notes --verify-tag
```

## Dependabot for actions and packages
```yaml
# .github/dependabot.yml
version: 2
updates:
  - package-ecosystem: github-actions
    directory: /
    schedule: { interval: weekly }
  - package-ecosystem: npm
    directory: /
    schedule: { interval: weekly }
    groups: { minor-and-patch: { update-types: [minor, patch] } }
```

## GitLab CI equivalent (sketch)
```yaml
stages: [check, deploy]
default: { image: node:lts, cache: { key: { files: [package-lock.json] }, paths: [.npm/] } }
check:
  stage: check
  script: [npm ci --cache .npm, npm run lint, npm test, npm run build]
  artifacts: { paths: [dist/], expire_in: 1 week }
deploy_production:
  stage: deploy
  environment: { name: production, url: https://<domain> }
  rules: [{ if: '$CI_COMMIT_BRANCH == "main"', when: manual }]
  id_tokens: { CLOUD_ID_TOKEN: { aud: <audience> } }   # OIDC to cloud
  script: [./scripts/deploy.sh]
```
- Protect the `production` environment and the `main` branch. Mark variables as protected and masked.
- Pin images by digest for critical jobs.
