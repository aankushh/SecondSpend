import '@mdi/font/css/materialdesignicons.css'
import 'vuetify/styles'
import { createVuetify } from 'vuetify'

export function createAppVuetify() {
  return createVuetify({
    theme: {
      defaultTheme: 'light',
      themes: {
        light: {
          colors: { primary: '#1f4e79', secondary: '#455a64', surface: '#ffffff', background: '#f4f6f8' },
        },
      },
    },
    defaults: { VCard: { variant: 'flat', border: true } },
  })
}
