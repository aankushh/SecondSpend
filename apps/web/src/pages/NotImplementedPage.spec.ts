import { flushPromises } from '@vue/test-utils'
import { describe, expect, it } from 'vitest'
import { navItems } from '@/router/navigation'
import { mountWithApp } from '@/test-utils'
import App from '@/layouts/DashboardLayout.vue'

describe('module placeholders', () => {
  const modules = navItems.filter((item) => item.name !== 'overview')

  it.each(modules.map((m) => [m.title, m.path] as const))('%s is an honest placeholder', async (title, path) => {
    const { wrapper, router } = mountWithApp(App)
    await router.push(path)
    await flushPromises()
    expect(wrapper.text()).toContain('Not implemented yet')
    expect(wrapper.find('h1').text()).toBe(title)
    expect(wrapper.text()).not.toMatch(/\d{2,}\s?(complaints|grievances|wards)/i)
  })

  it('lists all eight navigation entries', async () => {
    const { wrapper, router } = mountWithApp(App)
    await router.push('/')
    await flushPromises()
    for (const item of navItems) {
      expect(wrapper.find(`[data-testid="nav-${item.name}"]`).exists()).toBe(true)
    }
    expect(navItems.map((i) => i.title)).toEqual([
      'Overview',
      'Jurisdictions',
      'Grievances',
      'Sources & Evidence',
      'Investigations',
      'Finance',
      'Reports',
      'Administration',
    ])
  })

  it('shows a not-found page for unknown routes', async () => {
    const { wrapper, router } = mountWithApp(App)
    await router.push('/nope')
    await flushPromises()
    expect(wrapper.text()).toContain('Page not found')
  })

  it('has no login screen or sign-in controls', async () => {
    const { wrapper, router } = mountWithApp(App)
    await router.push('/')
    await flushPromises()
    expect(wrapper.text()).not.toMatch(/sign in|log in|password/i)
  })
})
