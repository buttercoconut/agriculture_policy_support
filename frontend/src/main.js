import { createApp } from 'vue'
import App from './App.vue'
import axios from 'axios'

// 전역 axios 인스턴스 설정
const api = axios.create({
  baseURL: 'http://localhost:8000/api',
})

const app = createApp(App)
app.config.globalProperties.$api = api
app.mount('#app')