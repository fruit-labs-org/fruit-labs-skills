// Playwright Test config (verified against playwright.dev/docs/test-configuration, Playwright 1.66).
import { defineConfig, devices } from '@playwright/test';

const baseURL = process.env.BASE_URL ?? 'http://localhost:3000';

export default defineConfig({
  testDir: 'tests',
  fullyParallel: true,
  forbidOnly: !!process.env.CI,            // fail CI if a test.only slipped in
  retries: process.env.CI ? 2 : 0,         // retries surface flakiness; they don't hide it (see report)
  workers: process.env.CI ? 2 : undefined,
  globalTimeout: 60 * 60 * 1000,           // whole run fails with a report instead of hanging
  reporter: [['html', { open: 'never' }], ['junit', { outputFile: 'results/junit.xml' }], ['list']],
  use: {
    baseURL,
    trace: 'on-first-retry',               // proof for every failure that was retried
    screenshot: 'only-on-failure',
    video: 'retain-on-failure',
    testIdAttribute: 'data-testid',
  },
  projects: [
    { name: 'setup', testMatch: /.*\.setup\.ts/ },
    { name: 'chromium', use: { ...devices['Desktop Chrome'] }, dependencies: ['setup'] },
    { name: 'webkit-mobile', use: { ...devices['iPhone 15'] }, dependencies: ['setup'] },
  ],
  webServer: process.env.BASE_URL
    ? undefined                            // testing a deployed staging URL: don't start a server
    : { command: 'npm run start', url: baseURL, reuseExistingServer: !process.env.CI },
});
