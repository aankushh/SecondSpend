import { describe, expect, it } from 'vitest'
import { mountWithApp } from '@/test-utils'
import EmptyState from './EmptyState.vue'
import ErrorState from './ErrorState.vue'
import LoadingState from './LoadingState.vue'

describe('shared state components', () => {
  it('LoadingState announces its label politely', () => {
    const { wrapper } = mountWithApp(LoadingState, { props: { label: 'Loading things…' } })
    expect(wrapper.attributes('role')).toBe('status')
    expect(wrapper.text()).toContain('Loading things…')
  })

  it('ErrorState is an alert and emits retry', async () => {
    const { wrapper } = mountWithApp(ErrorState, { props: { message: 'It broke' } })
    expect(wrapper.find('[role="alert"]').exists()).toBe(true)
    expect(wrapper.text()).toContain('It broke')
    await wrapper.find('button').trigger('click')
    expect(wrapper.emitted('retry')).toHaveLength(1)
  })

  it('EmptyState shows title and message', () => {
    const { wrapper } = mountWithApp(EmptyState, { props: { title: 'Nothing here', message: 'No data exists.' } })
    expect(wrapper.text()).toContain('Nothing here')
    expect(wrapper.text()).toContain('No data exists.')
  })
})
