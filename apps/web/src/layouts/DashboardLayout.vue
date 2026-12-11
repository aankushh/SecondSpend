<script setup lang="ts">
import { computed, ref } from 'vue'
import { useDisplay } from 'vuetify'
import { useRoute } from 'vue-router'
import ConnectivityChip from '@/components/ConnectivityChip.vue'
import { navItems } from '@/router/navigation'

const { mdAndUp } = useDisplay()
const route = useRoute()
const drawerOpen = ref<boolean | null>(null)
const showDrawer = computed({
  get: () => (drawerOpen.value === null ? mdAndUp.value : drawerOpen.value),
  set: (value: boolean) => {
    drawerOpen.value = value
  },
})
const title = computed(() => route.meta.title ?? 'The Second Spend')
</script>

<template>
  <v-app>
    <v-navigation-drawer v-model="showDrawer" :permanent="mdAndUp" aria-label="Main navigation">
      <v-list-item title="The Second Spend" subtitle="Internal dashboard" class="py-4" />
      <v-divider />
      <v-list nav density="comfortable">
        <v-list-item
          v-for="item in navItems"
          :key="item.name"
          :to="item.path"
          :prepend-icon="item.icon"
          :title="item.title"
          :data-testid="`nav-${item.name}`"
          exact
        />
      </v-list>
    </v-navigation-drawer>

    <v-app-bar flat border>
      <v-app-bar-nav-icon v-if="!mdAndUp" aria-label="Open navigation" @click="showDrawer = !showDrawer" />
      <v-app-bar-title>{{ title }}</v-app-bar-title>
      <template #append>
        <v-chip size="small" variant="outlined" class="mr-2 d-none d-sm-flex">Development build</v-chip>
        <ConnectivityChip class="mr-4" />
      </template>
    </v-app-bar>

    <v-main>
      <v-container fluid class="pa-4 pa-md-6">
        <router-view />
      </v-container>
    </v-main>
  </v-app>
</template>
