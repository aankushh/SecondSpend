<script setup lang="ts">
import { computed } from 'vue'
import ErrorState from '@/components/ErrorState.vue'
import LoadingState from '@/components/LoadingState.vue'
import PageHeader from '@/components/PageHeader.vue'
import StatusCard, { type Tone } from '@/components/StatusCard.vue'
import { useConnectivityStore } from '@/stores/connectivity'

const store = useConnectivityStore()

const apiCard = computed<{ tone: Tone; text: string; detail: string }>(() => {
  if (store.state === 'unreachable' || store.state === 'error') {
    return { tone: 'bad', text: 'Unreachable', detail: 'The browser could not get an answer from the API.' }
  }
  if (store.state === 'idle' || store.state === 'loading') {
    return { tone: 'unknown', text: 'Checking…', detail: '' }
  }
  return { tone: 'ok', text: 'Running', detail: 'The API process answered its liveness check.' }
})

function checkCard(name: 'database' | 'postgis'): { tone: Tone; text: string; detail: string } {
  const result = store.ready?.checks[name]
  if (!result) {
    return { tone: 'unknown', text: 'Not checked', detail: 'Readiness is unknown while the API is unreachable.' }
  }
  if (result.status === 'ok') {
    return {
      tone: 'ok',
      text: name === 'postgis' ? 'Available' : 'Connected',
      detail: result.version ? `PostGIS ${result.version}` : '',
    }
  }
  const skipped = result.reason === 'skipped'
  return {
    tone: skipped ? 'unknown' : 'bad',
    text: skipped ? 'Not checked' : 'Unavailable',
    detail: skipped ? 'Skipped because the database is unavailable.' : `Reason: ${result.reason ?? 'unknown'}`,
  }
}

const dbCard = computed(() => checkCard('database'))
const gisCard = computed(() => checkCard('postgis'))
const requestId = computed(() => store.ready?.request_id ?? store.liveRequestId)
</script>

<template>
  <PageHeader
    title="Overview"
    subtitle="Live status of the application's own components. No civic data is loaded yet."
  />

  <LoadingState v-if="store.state === 'idle' || (store.state === 'loading' && !store.checkedAt)" label="Checking backend…" />

  <template v-else>
    <ErrorState
      v-if="store.state === 'error'"
      title="The API returned an unexpected error"
      :message="store.errorMessage ?? 'Unexpected error.'"
      @retry="store.refresh()"
    />
    <ErrorState
      v-else-if="store.state === 'unreachable'"
      title="Backend unreachable"
      message="The API did not respond. Start it using the steps in infrastructure/docker/README.md, then try again."
      @retry="store.refresh()"
    />

    <v-row>
      <v-col cols="12" md="4">
        <StatusCard title="API" :tone="apiCard.tone" :status-text="apiCard.text" :detail="apiCard.detail" />
      </v-col>
      <v-col cols="12" md="4">
        <StatusCard title="Database (PostgreSQL)" :tone="dbCard.tone" :status-text="dbCard.text" :detail="dbCard.detail" />
      </v-col>
      <v-col cols="12" md="4">
        <StatusCard title="PostGIS" :tone="gisCard.tone" :status-text="gisCard.text" :detail="gisCard.detail" />
      </v-col>
    </v-row>

    <div class="d-flex align-center flex-wrap ga-3 mt-4">
      <v-btn variant="outlined" prepend-icon="mdi-refresh" :loading="store.state === 'loading'" @click="store.refresh()">
        Re-check
      </v-btn>
      <span v-if="store.checkedAt" class="text-body-2 text-medium-emphasis">
        Last checked {{ store.checkedAt.toLocaleTimeString() }}
        <template v-if="requestId"> · request <code data-testid="request-id" style="word-break: break-all">{{ requestId }}</code></template>
      </span>
    </div>

    <v-alert type="info" variant="tonal" class="mt-6" density="comfortable">
      This is an application foundation. Jurisdictions, grievances, evidence and finance modules are not implemented, and
      no authentication exists yet.
    </v-alert>
  </template>
</template>
