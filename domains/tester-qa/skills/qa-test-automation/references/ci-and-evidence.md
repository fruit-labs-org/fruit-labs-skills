# CI setup and evidence

## GitHub Actions essentials
- Use the workflow in `../examples/github-actions/tests.yml` (versions from playwright.dev CI guide: `actions/checkout@v6`, `actions/setup-node@v6`, `actions/upload-artifact@v5`).
- `npx playwright install --with-deps` installs browsers + OS dependencies on the runner.
- Upload reports with `if: ${{ !cancelled() }}` so failing runs still keep evidence.
- Set `timeout-minutes` on jobs and `globalTimeout` in the Playwright config.
- Secrets: `${{ secrets.NAME }}` mapped to env vars; never echo them; use dedicated low-privilege test accounts.
- Sharding: matrix `shardIndex: [1,2,3,4]`, run `npx playwright test --shard=${{ matrix.shardIndex }}/4` with the `blob` reporter, then merge reports with `npx playwright merge-reports` (see Playwright sharding docs).

## Reading results
- HTML report: download `playwright-report` artifact, unzip, `npx playwright show-report <folder>` (needs a server; opening the file directly doesn't work).
- Trace: `npx playwright show-trace path/to/trace.zip` or drag into https://trace.playwright.dev (loads locally in the browser).
- Trace modes: `on-first-retry` (default choice), `retain-on-failure` (when you don't retry), `on` (heavy; debugging only).

## Evidence to attach when reporting "done"
- Command + summary line per suite.
- HTML report link or artifact name and run URL.
- For each critical journey: final-state screenshot from the report or trace.
- Coverage summary for units.
- List of flaky/quarantined tests with tickets.
Report as a plain bulleted list so it can be pasted into chat or email.
