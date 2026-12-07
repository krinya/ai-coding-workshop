import { expect, test, type Page } from '@playwright/test'

// Created by global-setup.ts (backend/scripts/seed_e2e_user.py)
const USERNAME = 'e2e-user'

function password(): string {
  const value = process.env.E2E_PASSWORD
  if (!value) throw new Error('E2E_PASSWORD is not set — global-setup.ts should set it')
  return value
}

async function signIn(page: Page, username: string, secret: string) {
  await page.goto('/')
  await page.getByLabel('Username').fill(username)
  await page.getByLabel('Password').fill(secret)
  await page.getByRole('button', { name: 'Sign in' }).click()
}

test('signs in, stays signed in after a reload, and signs out', async ({ page }) => {
  await signIn(page, USERNAME, password())
  await expect(page.getByText(`Signed in as ${USERNAME}`)).toBeVisible()

  await page.reload()
  await expect(page.getByText(`Signed in as ${USERNAME}`)).toBeVisible()

  await page.getByRole('button', { name: 'Sign out' }).click()
  await expect(page.getByRole('button', { name: 'Sign in' })).toBeVisible()

  await page.reload()
  await expect(page.getByRole('button', { name: 'Sign in' })).toBeVisible()
})

test('a wrong password shows an error', async ({ page }) => {
  await signIn(page, USERNAME, 'not-the-password')
  await expect(page.getByRole('alert')).toHaveText('Wrong username or password.')
})
