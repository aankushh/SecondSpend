import { expect, test } from '@playwright/test'

// Requires the full stack (database + API + web). See infrastructure/docker/README.md.
test('Overview shows real backend, database and PostGIS connectivity', async ({ page }) => {
  await page.goto('/')
  await expect(page.getByTestId('connectivity-chip')).toContainText('Backend connected')
  await expect(page.getByTestId('status-api')).toContainText('Running')
  await expect(page.getByTestId('status-database-postgresql')).toContainText('Connected')
  await expect(page.getByTestId('status-postgis')).toContainText('Available')
  await expect(page.getByTestId('status-postgis')).toContainText(/PostGIS \d+\.\d+/)
})

test('a module page is an honest placeholder', async ({ page }) => {
  await page.goto('/')
  await page.getByTestId('nav-grievances').click()
  await expect(page.getByRole('heading', { level: 1 })).toHaveText('Grievances')
  await expect(page.getByText('Not implemented yet')).toBeVisible()
})
