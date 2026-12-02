import { expect, test } from '@playwright/test';
import 'dotenv/config';

/*
  Safety-first scaffold. Replace TODO locators only after receiving written
  authorisation and a role/test-data matrix. Use synthetic credentials in a
  local .env file; never commit them. The authenticated tests skip by design
  until the inputs below are defined and verified against the real UI.
*/

const email = process.env.CAMPUSPE_TEST_EMAIL;
const password = process.env.CAMPUSPE_TEST_PASSWORD;
const enabled = process.env.RUN_AUTHORISED_TESTS === 'true' && Boolean(email && password);

async function login(page: import('@playwright/test').Page) {
  await page.goto('/');
  // TODO: replace with an agreed stable login route and data-testid selectors.
  await page.getByTestId('login-link').click();
  await page.getByTestId('email-input').fill(email!);
  await page.getByTestId('password-input').fill(password!);
  await page.getByTestId('login-submit').click();
  await expect(page.getByTestId('authenticated-home')).toBeVisible();
}

test.describe('CampusPe authorised regression smoke', () => {
  test.skip(!enabled, 'Requires written authorisation, reachable pre-prod, synthetic credentials, and verified selectors.');

  test('AUTH-004: authorised user can log in', async ({ page }) => {
    await login(page);
    await expect(page.getByTestId('authenticated-home')).toBeVisible();
  });

  test('AUTH-006: logout prevents returning to protected content', async ({ page }) => {
    await login(page);
    await page.getByTestId('logout-button').click();
    await page.goBack();
    await expect(page.getByTestId('login-submit')).toBeVisible();
  });

  test('PRO-001: profile change persists after refresh', async ({ page }) => {
    await login(page);
    await page.getByTestId('profile-link').click();
    const value = `QA-${Date.now()}`;
    await page.getByTestId('profile-headline-input').fill(value);
    await page.getByTestId('profile-save').click();
    await page.reload();
    await expect(page.getByTestId('profile-headline-input')).toHaveValue(value);
  });

  test('SRCH-003: filters can be applied and cleared', async ({ page }) => {
    await login(page);
    await page.getByTestId('search-link').click();
    await page.getByTestId('filter-toggle').click();
    await page.getByTestId('filter-first-option').check();
    await expect(page.getByTestId('active-filter-count')).toHaveText(/1/);
    await page.getByTestId('clear-filters').click();
    await expect(page.getByTestId('active-filter-count')).toHaveText(/0/);
  });

});

test('SMK-001: public application shell responds with CampusPe metadata', async ({ request }) => {
  const response = await request.get('/');
  expect(response.status()).toBe(200);
  const html = await response.text();
  expect(html).toContain('<title>CampusPe');
  expect(html).toContain('Jobs, internships and colleges in India');
});
