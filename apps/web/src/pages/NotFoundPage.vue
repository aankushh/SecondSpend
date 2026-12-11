<script setup lang="ts">
import EmptyState from '@/components/EmptyState.vue'
</script>

<template>
  <v-card>
    <EmptyState title="Page not found" message="There is no page at this address." icon="mdi-map-marker-question-outline">
      <v-btn to="/" class="mt-4" color="primary" variant="tonal">Go to Overview</v-btn>
    </EmptyState>
  </v-card>
</template>
