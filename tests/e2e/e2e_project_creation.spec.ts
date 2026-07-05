import { test, expect } from '@playwright/test';

test('create project via url', async ({ page }) => {
  await page.goto('/projects/new');
  await expect(page.getByRole('heading', { name: 'Create New Project' })).toBeVisible();
  
  await page.fill('input[placeholder="https://example.com"]', 'https://example.com');
  await page.click('button:has-text("Start Analysis")');
  
  // Expect to redirect to jobs page or show progress
  // await expect(page).toHaveURL(/.*\/jobs\/.*/);
});
