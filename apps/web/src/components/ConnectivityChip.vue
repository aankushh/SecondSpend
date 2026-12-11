<script setup lang="ts">
import { computed } from 'vue'
import { useConnectivityStore } from '@/stores/connectivity'

const store = useConnectivityStore()

const view = computed(() => {
  switch (store.state) {
    case 'ready':
      return { text: 'Backend connected', color: 'success', icon: 'mdi-check-circle' }
    case 'degraded':
      return { text: 'Backend degraded', color: 'warning', icon: 'mdi-alert' }
    case 'unreachable':
    case 'error':
      return { text: 'Backend unreachable', color: 'error', icon: 'mdi-close-circle' }
    default:
      return { text: 'Checking backend…', color: 'grey', icon: 'mdi-timer-sand' }
  }
})
</script>

<template>
  <v-chip :color="view.color" :prepend-icon="view.icon" size="small" variant="tonal" data-testid="connectivity-chip">
    {{ view.text }}
  </v-chip>
</template>
