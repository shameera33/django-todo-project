import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api/axios'

export const useAuthStore = defineStore('auth', () => {
  const token = ref(localStorage.getItem('token'))
  const username = ref(localStorage.getItem('username'))

  const isLoggedIn = computed(() => !!token.value)

  async function login(credentials) {
    const { data } = await api.post('/login/', credentials)

    token.value = data.token
    username.value = data.username

    localStorage.setItem('token', data.token)
    localStorage.setItem('username', data.username)
  }

  async function signup(payload) {
    await api.post('/signup/', payload)
  }

  function clearSession() {
    token.value = null
    username.value = null

    localStorage.removeItem('token')
    localStorage.removeItem('username')
  }

  async function logout() {
    try {
      await api.post('/logout/')
    } catch (error) {
      // Even if the server call fails, log the user out here.
    }

    clearSession()
  }

  return { token, username, isLoggedIn, login, signup, logout }
})