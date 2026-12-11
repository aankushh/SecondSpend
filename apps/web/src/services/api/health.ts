import type { LiveResponse, ReadyResponse } from '@/types/health'
import { getJson } from './client'

export function getLive(): Promise<LiveResponse> {
  return getJson<LiveResponse>('/api/v1/health/live')
}

/** Readiness answers 503 with a valid body when a dependency is down. */
export function getReady(): Promise<ReadyResponse> {
  return getJson<ReadyResponse>('/api/v1/health/ready', { acceptStatuses: [503] })
}
