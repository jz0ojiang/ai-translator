import { createApp } from 'vue'
import { createPinia } from 'pinia'
import './style.css'
import 'animate.css';
import App from './App.vue'

const pinia = createPinia()

declare global {
    interface Window {
      pywebview: any;
    }
  }

createApp(App)
    .use(pinia)
    .mount('#app')
