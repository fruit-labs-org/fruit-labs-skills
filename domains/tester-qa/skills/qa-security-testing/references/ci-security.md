# Security checks in CI (GitHub Actions sketch)

Run on pull requests and nightly. Fail on agreed thresholds; publish reports as artifacts (private repos only).

```yaml
name: security
on:
  pull_request:
  schedule:
    - cron: '0 3 * * *'
jobs:
  deps-and-secrets:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v6
        with:
          fetch-depth: 0            # full history for secret scanning
      - uses: actions/setup-node@v6
        with:
          node-version: lts/*
      - run: npm ci
      - run: npm audit --audit-level=high --omit=dev
      - name: gitleaks (docker image)
        run: docker run --rm -v "$PWD":/repo ghcr.io/gitleaks/gitleaks:latest git /repo --redact -v
  zap-baseline:
    runs-on: ubuntu-latest
    steps:
      - name: ZAP baseline against the preview/staging URL (authorised)
        run: |
          mkdir -p zap && chmod 777 zap
          docker run --rm -v "$PWD/zap":/zap/wrk/:rw -t ghcr.io/zaproxy/zaproxy:stable \
            zap-baseline.py -t "${{ vars.STAGING_URL }}" -r zap-baseline.html -J zap-baseline.json -I
      - uses: actions/upload-artifact@v5
        if: ${{ !cancelled() }}
        with:
          name: zap-baseline
          path: zap/
```
- `-I` = don't fail on warnings (start lenient, then remove once WARNs are triaged). Exit code 1 still fails on FAIL rules.
- Python projects: add `pypa/gh-action-pip-audit@v1.1.0` with `inputs: requirements.txt`, or run `pip-audit -r requirements.txt`.
- Pin image tags/digests if your policy requires reproducible builds.
