import { createRouter, createWebHistory } from 'vue-router'
import { navItems } from './navigation'

export function createAppRouter(history = createWebHistory()) {
  return createRouter({
    history,
    routes: [
      {
        path: '/',
        name: 'overview',
        component: () => import('@/pages/OverviewPage.vue'),
        meta: { title: 'Overview' },
      },
      ...navItems
        .filter((item) => item.name !== 'overview')
        .map((item) => ({
          path: item.path,
          name: item.name,
          component: () => import('@/pages/NotImplementedPage.vue'),
          meta: { title: item.title, purpose: item.purpose },
        })),
      {
        path: '/:pathMatch(.*)*',
        name: 'not-found',
        component: () => import('@/pages/NotFoundPage.vue'),
        meta: { title: 'Page not found' },
      },
    ],
  })
}
