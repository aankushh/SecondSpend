import { afterEach, describe, expect, it, vi } from 'vitest'
import { ApiError, ApiUnreachableError, getJson } from './client'

afterEach(() => vi.unstubAllGlobals())

describe('getJson', () => {
  it('returns parsed JSON on success', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response('{"a":1}', { status: 200 })))
    expect(await getJson<{ a: number }>('/x')).toEqual({ a: 1 })
  })

  it('throws ApiUnreachableError when the network fails', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => Promise.reject(new TypeError('offline'))))
    await expect(getJson('/x')).rejects.toBeInstanceOf(ApiUnreachableError)
  })

  it('maps the API error envelope to ApiError', async () => {
    const body = { error: { code: 'not_found', message: 'nope', details: [], request_id: 'r1' } }
    vi.stubGlobal('fetch', vi.fn(async () => new Response(JSON.stringify(body), { status: 404 })))
    await expect(getJson('/x')).rejects.toMatchObject({ status: 404, code: 'not_found', requestId: 'r1' })
    await expect(getJson('/x')).rejects.toBeInstanceOf(ApiError)
  })

  it('accepts listed non-2xx statuses as results', async () => {
    vi.stubGlobal('fetch', vi.fn(async () => new Response('{"s":"down"}', { status: 503 })))
    expect(await getJson('/x', { acceptStatuses: [503] })).toEqual({ s: 'down' })
  })
})
