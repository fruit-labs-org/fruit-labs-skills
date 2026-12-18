// Log in once, save storage state; tests that need a user reuse it (fast, no UI login per test).
import { test as setup, expect } from '@playwright/test';

const authFile = 'playwright/.auth/user.json';   // add playwright/.auth to .gitignore

setup('authenticate', async ({ page }) => {
  await page.goto('/login');
  await page.getByLabel('Email').fill(process.env.E2E_USER_EMAIL ?? '');
  await page.getByLabel('Password').fill(process.env.E2E_USER_PASSWORD ?? '');
  await page.getByRole('button', { name: 'Sign in' }).click();
  await expect(page.getByRole('button', { name: 'Account' })).toBeVisible();
  await page.context().storageState({ path: authFile });
});
