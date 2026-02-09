import { test, expect } from '@playwright/test';
import { LoginPage } from '../pages/loginPage';

test('Locked user login validation', async ({ page }) => {
  await page.goto('/');

  const login = new LoginPage(page);

  await login.login('locked_out_user', 'secret_sauce');

  const error = await login.getError();
  await expect(error).toContain('locked out');
});
