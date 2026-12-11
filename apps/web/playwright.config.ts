import { defineConfig, devices } from '@playwright/test'

// Runs against an already-running stack (see infrastructure/docker/README.md).
// E2E_BASE_URL defaults to the local Vite dev server.
export default defineConfig({
  testDir: './e2e',
  timeout: 30_000,
  retries: 0,
  reporter: [['list']],
  use: {
    baseURL: process.env['E2E_BASE_URL'] ?? 'http://localhost:5173',
    screenshot: 'only-on-failure',
  },
  projects: [{ name: 'chromium', use: { ...devices['Desktop Chrome'] } }],
})
