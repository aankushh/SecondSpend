<script setup lang="ts">
withDefaults(defineProps<{ label?: string }>(), { label: 'Loading…' })
</script>

<template>
  <div class="d-flex flex-column align-center justify-center pa-8" role="status" aria-live="polite">
    <v-progress-circular indeterminate color="primary" :size="36" aria-hidden="true" />
    <p class="text-body-2 text-medium-emphasis mt-3 mb-0">{{ label }}</p>
  </div>
</template>
