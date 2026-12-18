# Testing: axe-core accessibility + Playwright screenshots

Install locally in the project (never globally):
```bash
npm i -D @playwright/test @axe-core/playwright
npx playwright install chromium firefox webkit
```

## playwright.config.ts
```ts
import { defineConfig, devices } from '@playwright/test';

export default defineConfig({
  testDir: './e2e',
  fullyParallel: true,
  retries: process.env.CI ? 2 : 0,
  use: { baseURL: 'http://localhost:3000', trace: 'on-first-retry' },
  webServer: { command: 'npm run preview', url: 'http://localhost:3000', reuseExistingServer: !process.env.CI },
  expect: {
    toHaveScreenshot: { maxDiffPixelRatio: 0.01, threshold: 0.2 }, // tune per project
  },
  projects: [
    { name: 'chromium', use: { ...devices['Desktop Chrome'] } },
    { name: 'firefox',  use: { ...devices['Desktop Firefox'] } },
    { name: 'webkit',   use: { ...devices['Desktop Safari'] } },
  ],
});
```

## Accessibility spec (e2e/a11y.spec.ts)
```ts
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const pages = ['/', '/components/button', '/components/dialog', '/components/input'];
const themes = ['light', 'dark'] as const;

for (const path of pages) {
  for (const theme of themes) {
    test(`a11y ${path} (${theme})`, async ({ page }) => {
      await page.goto(path);
      await page.evaluate(t => { document.documentElement.dataset.theme = t; }, theme);
      const results = await new AxeBuilder({ page })
        .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
        .exclude('[data-test-ignore-a11y]')       // only for third-party embeds you can't fix; document each
        .analyze();
      expect(results.violations).toEqual([]);
    });
  }
}
```
Also test **open states**: click to open the Dialog/Menu/Tooltip, then run axe; closed overlays aren't in the DOM to be checked.

Tips:
- Attach the full results for debugging: `testInfo.attach('axe', { body: JSON.stringify(results, null, 2), contentType: 'application/json' })`.
- `disableRules([...])` only with a linked issue and an expiry; never as a permanent fix.
- `wcag22aa` covers the 2.2 rules axe can test automatically (for example target size). Most of 2.2 (focus not obscured, consistent help, redundant entry, accessible authentication, dragging) still needs manual checks.

## Keyboard spec (cheap, catches real bugs)
```ts
test('dialog traps focus and closes on Escape', async ({ page }) => {
  await page.goto('/components/dialog');
  await page.getByRole('button', { name: 'Open dialog' }).click();
  const dialog = page.getByRole('dialog');
  await expect(dialog).toBeVisible();
  await page.keyboard.press('Escape');
  await expect(dialog).toBeHidden();
  await expect(page.getByRole('button', { name: 'Open dialog' })).toBeFocused();
});
```

## Visual spec (e2e/visual.spec.ts)
```ts
import { test, expect } from '@playwright/test';

const components = ['button', 'input', 'dialog', 'spinner'];
for (const name of components) {
  for (const theme of ['light', 'dark'] as const) {
    test(`visual ${name} ${theme} @visual`, async ({ page }) => {
      await page.goto(`/components/${name}`);
      await page.evaluate(t => { document.documentElement.dataset.theme = t; }, theme);
      await page.evaluate(() => document.fonts.ready);
      await page.mouse.move(-1, -1);                 // no accidental hover
      await expect(page.locator('[data-demo]')).toHaveScreenshot(`${name}-${theme}.png`, {
        mask: [page.locator('[data-dynamic]')],      // dates, random avatars
      });
    });
  }
}
```
Facts to rely on (Playwright docs):
- Defaults: `animations: 'disabled'`, `caret: 'hide'`, `threshold: 0.2`, `scale: 'css'`, `maskColor: '#FF00FF'`.
- Baselines live in `<spec>.ts-snapshots/` named with project and platform, e.g. `button-light-chromium-darwin.png`. A baseline made on macOS will not match Linux CI.
- `--update-snapshots` (`-u`) modes: `all`, `changed` (the default when the flag has no value), `missing`, `none`.
- Rendering varies with OS, browser version, hardware, headless mode, even battery vs power. Generate and compare baselines in the **same pinned environment** (e.g. the official Playwright Docker image matching your Playwright version).

Workflow for an intentional change:
1. Change component → run visual tests → they fail.
2. Open the HTML report (`npx playwright show-report`), check the diff images.
3. If correct: `npx playwright test --grep @visual --update-snapshots` inside the CI image; commit baselines in the same PR; reviewer looks at the PNGs.

## Manual checks automation won't cover
- Keyboard-only run of each component (Tab, Shift+Tab, Enter, Space, Esc, arrows).
- One screen reader pass (VoiceOver on macOS/iOS, NVDA on Windows, TalkBack on Android).
- 200% zoom and 320 px width reflow (SC 1.4.10).
- Focus not hidden under sticky header/footer (2.4.11).
