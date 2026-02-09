import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/loginPage';
import { InventoryPage } from '../pages/inventoryPage';

test('Performance user checkout flow', async ({ page }) => {
  await page.goto('/');

  const login = new LoginPage(page);
  const inventory = new InventoryPage(page);

  await login.login('performance_glitch_user', 'secret_sauce');

  await inventory.resetAppState();
  await inventory.sortZtoA();

  await page.locator('.inventory_item button').first().click();
  await inventory.goToCart();

  await page.click('#checkout');
  await page.fill('#first-name', 'Perf');
  await page.fill('#last-name', 'User');
  await page.fill('#postal-code', '1207');
  await page.click('#continue');

  await expect(page.locator('.summary_info')).toBeVisible();

  await page.click('#finish');

  await expect(page.locator('.complete-header'))
    .toHaveText('THANK YOU FOR YOUR ORDER');

  await inventory.resetAppState();
  await inventory.logout();
});
