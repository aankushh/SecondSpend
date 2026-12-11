<script setup lang="ts">
defineProps<{ title: string; subtitle?: string }>()
</script>

<template>
  <header class="mb-4">
    <h1 class="text-h5 font-weight-medium">{{ title }}</h1>
    <p v-if="subtitle" class="text-body-2 text-medium-emphasis mt-1 mb-0">{{ subtitle }}</p>
  </header>
</template>
