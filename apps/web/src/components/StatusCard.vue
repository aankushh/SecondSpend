<script setup lang="ts">
import { computed } from 'vue'

export type Tone = 'ok' | 'bad' | 'unknown'

const props = defineProps<{ title: string; tone: Tone; statusText: string; detail?: string }>()

const color = computed(() => ({ ok: 'success', bad: 'error', unknown: 'grey' })[props.tone])
const icon = computed(
  () => ({ ok: 'mdi-check-circle', bad: 'mdi-alert-circle', unknown: 'mdi-help-circle' })[props.tone],
)
</script>

<template>
  <v-card class="h-100" :data-testid="`status-${title.toLowerCase().replace(/\W+/g, '-').replace(/^-|-$/g, '')}`">
    <v-card-text>
      <div class="d-flex align-center ga-2">
        <v-icon :icon="icon" :color="color" aria-hidden="true" />
        <h3 class="text-subtitle-1 font-weight-medium">{{ title }}</h3>
      </div>
      <p class="text-h6 mt-2 mb-0" :class="`text-${color}`">{{ statusText }}</p>
      <p v-if="detail" class="text-body-2 text-medium-emphasis mt-1 mb-0">{{ detail }}</p>
    </v-card-text>
  </v-card>
</template>
