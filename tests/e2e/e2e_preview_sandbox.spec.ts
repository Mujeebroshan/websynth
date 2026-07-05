import { test, expect } from '@playwright/test';

test('preview UI loads', async ({ page }) => {
  await page.goto('/projects/mock-123/preview');
  await expect(page.getByText('Live Preview')).toBeVisible();
  await expect(page.getByText('Code Viewer')).toBeVisible();
});
