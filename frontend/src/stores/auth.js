import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token') || null)
  const user = ref(JSON.parse(localStorage.getItem('user')) || null)

  const isAuthenticated = computed(() => !!token.value)

  async function login(email, password) {
    const params = new URLSearchParams()
    params.append('username', email)
    params.append('password', password)

    const response = await api.post('/token', params)
    token.value = response.data.access_token
    localStorage.setItem('token', token.value)
    
    // Get user details
    const userRes = await api.get('/users/me/')
    user.value = userRes.data
    localStorage.setItem('user', JSON.stringify(user.value))
  }

  async function register(email, password) {
    await api.post('/users/', { email, password })
    await login(email, password)
  }

  function logout() {
    token.value = null
    user.value = null
    localStorage.removeItem('token')
    localStorage.removeItem('user')
  }

  return { token, user, isAuthenticated, login, register, logout }
})
