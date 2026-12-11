<script setup lang="ts">
defineProps<{ title: string; message?: string; icon?: string }>()
</script>

<template>
  <div class="d-flex flex-column align-center text-center pa-8">
    <v-icon :icon="icon ?? 'mdi-tray-remove'" size="48" color="medium-emphasis" aria-hidden="true" />
    <h2 class="text-h6 mt-3">{{ title }}</h2>
    <p v-if="message" class="text-body-2 text-medium-emphasis mt-1 mb-0" style="max-width: 36rem">
      {{ message }}
    </p>
    <slot />
  </div>
</template>
