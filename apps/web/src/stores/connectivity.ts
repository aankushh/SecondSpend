import { defineStore } from 'pinia'
import { ApiUnreachableError } from '@/services/api/client'
import { getLive, getReady } from '@/services/api/health'
import type { ReadyResponse } from '@/types/health'

export type ConnectivityState = 'idle' | 'loading' | 'ready' | 'degraded' | 'unreachable' | 'error'

interface State {
  state: ConnectivityState
  liveRequestId: string | null
  ready: ReadyResponse | null
  errorMessage: string | null
  checkedAt: Date | null
}

/** Shared by the header status chip and the Overview page. The only global state. */
export const useConnectivityStore = defineStore('connectivity', {
  state: (): State => ({
    state: 'idle',
    liveRequestId: null,
    ready: null,
    errorMessage: null,
    checkedAt: null,
  }),
  actions: {
    async refresh(): Promise<void> {
      this.state = 'loading'
      this.errorMessage = null
      try {
        const live = await getLive()
        this.liveRequestId = live.request_id
        this.ready = await getReady()
        this.state = this.ready.status === 'ready' ? 'ready' : 'degraded'
      } catch (error) {
        this.ready = null
        if (error instanceof ApiUnreachableError) {
          this.state = 'unreachable'
        } else {
          this.state = 'error'
          this.errorMessage = error instanceof Error ? error.message : 'Unexpected error.'
        }
      } finally {
        this.checkedAt = new Date()
      }
    },
  },
})
