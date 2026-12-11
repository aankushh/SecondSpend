import { flushPromises } from '@vue/test-utils'
import { afterEach, describe, expect, it, vi } from 'vitest'
import { mountWithApp } from '@/test-utils'
import { useConnectivityStore } from '@/stores/connectivity'
import OverviewPage from './OverviewPage.vue'

function json(body: unknown, status = 200): Response {
  return new Response(JSON.stringify(body), { status, headers: { 'Content-Type': 'application/json' } })
}

const readyOk = {
  status: 'ready',
  checks: {
    database: { status: 'ok', reason: null, version: null },
    postgis: { status: 'ok', reason: null, version: '3.7' },
  },
  request_id: 'req-ready-1',
}

async function mountAfterRefresh(fetchImpl: typeof fetch) {
  vi.stubGlobal('fetch', fetchImpl)
  const mounted = mountWithApp(OverviewPage)
  await useConnectivityStore().refresh()
  await flushPromises()
  return mounted
}

afterEach(() => vi.unstubAllGlobals())

describe('OverviewPage', () => {
  it('shows real backend, database and PostGIS status when ready', async () => {
    const { wrapper } = await mountAfterRefresh(
      vi.fn(async (url: RequestInfo | URL) =>
        String(url).endsWith('/live') ? json({ status: 'ok', request_id: 'req-live-1' }) : json(readyOk),
      ),
    )
    expect(wrapper.get('[data-testid="status-api"]').text()).toContain('Running')
    expect(wrapper.get('[data-testid="status-database-postgresql"]').text()).toContain('Connected')
    const gis = wrapper.get('[data-testid="status-postgis"]').text()
    expect(gis).toContain('Available')
    expect(gis).toContain('PostGIS 3.7')
    expect(wrapper.get('[data-testid="request-id"]').text()).toBe('req-ready-1')
  })

  it('shows degraded state when readiness returns 503', async () => {
    const down = {
      status: 'unavailable',
      checks: {
        database: { status: 'unavailable', reason: 'unreachable', version: null },
        postgis: { status: 'unavailable', reason: 'skipped', version: null },
      },
      request_id: 'req-ready-2',
    }
    const { wrapper } = await mountAfterRefresh(
      vi.fn(async (url: RequestInfo | URL) =>
        String(url).endsWith('/live') ? json({ status: 'ok', request_id: 'x' }) : json(down, 503),
      ),
    )
    expect(wrapper.get('[data-testid="status-api"]').text()).toContain('Running')
    expect(wrapper.get('[data-testid="status-database-postgresql"]').text()).toContain('Unavailable')
    expect(wrapper.get('[data-testid="status-postgis"]').text()).toContain('Not checked')
  })

  it('shows an honest error when the API cannot be reached', async () => {
    const { wrapper } = await mountAfterRefresh(vi.fn(async () => Promise.reject(new TypeError('network'))))
    expect(wrapper.find('[role="alert"]').text()).toContain('Backend unreachable')
    expect(wrapper.get('[data-testid="status-api"]').text()).toContain('Unreachable')
    expect(wrapper.get('[data-testid="status-postgis"]').text()).toContain('Not checked')
  })

  it('contains no fabricated figures', async () => {
    const { wrapper } = await mountAfterRefresh(vi.fn(async () => Promise.reject(new TypeError('network'))))
    expect(wrapper.text()).not.toMatch(/₹|\bcrore\b|\blakh\b|\bward 70\b/i)
  })
})
