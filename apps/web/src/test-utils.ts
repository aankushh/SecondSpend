import { createPinia, setActivePinia } from 'pinia'
import { mount, type ComponentMountingOptions } from '@vue/test-utils'
import { createMemoryHistory } from 'vue-router'
import type { Component } from 'vue'
import { createAppVuetify } from './plugins'
import { createAppRouter } from './router'

/** Mounts a component with Vuetify, Pinia and a memory router, as in the real app. */
export function mountWithApp<T extends Component>(component: T, options: ComponentMountingOptions<T> = {}) {
  const pinia = createPinia()
  setActivePinia(pinia)
  const router = createAppRouter(createMemoryHistory())
  const wrapper = mount(component as Component, {
    ...(options as object),
    global: { plugins: [pinia, router, createAppVuetify()], ...(options.global ?? {}) },
  })
  return { wrapper, router, pinia }
}
