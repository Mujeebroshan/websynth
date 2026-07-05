import { test, expect } from '@playwright/test';

test('generation flow UI', async ({ page }) => {
  await page.goto('/projects/mock-123/generate');
  await expect(page.getByText('Generator Engine')).toBeVisible();
  
  // Select LLM
  await page.click('button[role="combobox"]');
  await page.click('text=Gemini 1.5 Pro');
  
  // Click Generate
  await page.click('button:has-text("Start Generation")');
});
