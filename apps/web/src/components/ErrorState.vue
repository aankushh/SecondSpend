<script setup lang="ts">
withDefaults(defineProps<{ title?: string; message: string; retryLabel?: string }>(), {
  title: 'Something went wrong',
  retryLabel: 'Try again',
})
defineEmits<{ retry: [] }>()
</script>

<template>
  <v-alert type="error" variant="tonal" role="alert" :title="title" class="my-2">
    <p class="mb-3">{{ message }}</p>
    <v-btn variant="outlined" size="small" prepend-icon="mdi-refresh" @click="$emit('retry')">
      {{ retryLabel }}
    </v-btn>
  </v-alert>
</template>
