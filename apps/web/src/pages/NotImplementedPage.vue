<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import EmptyState from '@/components/EmptyState.vue'
import PageHeader from '@/components/PageHeader.vue'

const route = useRoute()
const title = computed(() => route.meta.title ?? 'Module')
const purpose = computed(() => route.meta.purpose ?? '')
</script>

<template>
  <PageHeader :title="title" :subtitle="purpose" />
  <v-card>
    <EmptyState
      title="Not implemented yet"
      message="This module has not been built. It shows no data because none exists; nothing here is a sample or estimate. It needs its own evidence, design and approval first."
      icon="mdi-hammer-wrench"
    />
  </v-card>
</template>
