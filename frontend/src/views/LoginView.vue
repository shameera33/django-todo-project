<script setup>
import { reactive, ref } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

const form = reactive({ username: '', password: '' })
const errorMessage = ref('')
const loading = ref(false)

async function submit() {
  errorMessage.value = ''
  loading.value = true

  try {
    await auth.login(form)
    router.push(route.query.next || { name: 'tasks' })
  } catch (error) {
    errorMessage.value =
      error.response?.data?.detail ||
      'Could not log in. Is the server running?'
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-wrapper">
    <a class="logo auth-logo">TaskFlow<span>.</span></a>

    <div v-if="route.query.registered" class="auth-message">
      Account created successfully. Please log in.
    </div>

    <div v-if="route.query.loggedOut" class="auth-message">
      You have been logged out.
    </div>

    <div class="auth-card">
      <h1 class="auth-title">Welcome back</h1>
      <p class="auth-subtitle">Log in to manage your tasks.</p>

      <form @submit.prevent="submit">
        <p v-if="errorMessage" class="auth-error">{{ errorMessage }}</p>

        <div class="form-group">
          <label for="username">Username</label>
          <input
            id="username"
            v-model="form.username"
            type="text"
            placeholder="Enter your username"
            required
          />
        </div>

        <div class="form-group">
          <label for="password">Password</label>
          <input
            id="password"
            v-model="form.password"
            type="password"
            placeholder="Enter your password"
            required
          />
        </div>

        <button type="submit" class="primary-btn auth-submit" :disabled="loading">
          {{ loading ? 'Logging in...' : 'Log In' }}
        </button>
      </form>

      <p class="auth-switch">
        New here?
        <RouterLink :to="{ name: 'signup' }">Create an account</RouterLink>
      </p>
    </div>

    <p class="auth-footer">TaskFlow &copy; 2026. Stay productive.</p>
  </div>
</template>