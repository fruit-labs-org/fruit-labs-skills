// Automated accessibility smoke check with axe (catches only part of WCAG; manual checks still required).
import { test, expect } from '@playwright/test';
import AxeBuilder from '@axe-core/playwright';

const pages = ['/', '/products/sample-item', '/checkout'];

for (const path of pages) {
  test(`a11y: ${path} has no automatically detectable WCAG 2.2 A/AA violations`, async ({ page }, testInfo) => {
    await page.goto(path);
    const results = await new AxeBuilder({ page })
      .withTags(['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'])
      .exclude('[data-third-party-widget]')   // document every exclusion in the report
      .analyze();

    await testInfo.attach('axe-results.json', {
      body: JSON.stringify(results, null, 2),
      contentType: 'application/json',
    });
    expect(results.violations).toEqual([]);
  });
}
