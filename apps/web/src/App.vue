<script setup lang="ts">
import { onMounted } from 'vue'
import DashboardLayout from '@/layouts/DashboardLayout.vue'
import { useConnectivityStore } from '@/stores/connectivity'

const connectivity = useConnectivityStore()
onMounted(() => {
  void connectivity.refresh()
})
</script>

<template>
  <DashboardLayout />
</template>
