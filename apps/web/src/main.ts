import { createPinia } from 'pinia'
import { createApp } from 'vue'
import App from './App.vue'
import { createAppVuetify } from './plugins'
import { createAppRouter } from './router'

createApp(App).use(createPinia()).use(createAppRouter()).use(createAppVuetify()).mount('#app')
