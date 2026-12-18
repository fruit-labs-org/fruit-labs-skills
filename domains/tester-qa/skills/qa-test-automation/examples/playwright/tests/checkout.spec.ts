// E2E example: role-based locators, web-first assertions, no fixed sleeps.
import { test, expect } from '@playwright/test';

test.describe('checkout', () => {
  test.beforeEach(async ({ page }) => {
    await page.goto('/products/sample-item');
  });

  test('REQ-112: guest can add an item and reach payment', async ({ page }) => {
    await page.getByRole('button', { name: 'Add to cart' }).click();
    await expect(page.getByRole('status')).toHaveText(/added to cart/i);

    await page.getByRole('link', { name: /cart \(1\)/i }).click();
    await page.getByRole('button', { name: 'Checkout' }).click();

    await page.getByLabel('Email').fill('qa+guest@example.com');
    await page.getByRole('button', { name: 'Continue to payment' }).click();

    await expect(page).toHaveURL(/\/checkout\/payment/);
    await expect(page.getByRole('heading', { level: 1 })).toHaveText('Payment');
  });

  test('REQ-113: invalid email shows an accessible error', async ({ page }) => {
    await page.getByRole('button', { name: 'Add to cart' }).click();
    await page.goto('/checkout');
    await page.getByLabel('Email').fill('not-an-email');
    await page.getByRole('button', { name: 'Continue to payment' }).click();

    const email = page.getByLabel('Email');
    await expect(email).toHaveAttribute('aria-invalid', 'true');
    await expect(page.getByText('Enter a valid email address')).toBeVisible();
  });
});
