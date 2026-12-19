<script setup>
import { reactive, ref } from 'vue'
import { RouterLink, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const router = useRouter()

const form = reactive({ username: '', password: '', password2: '' })
const errors = ref({})
const loading = ref(false)

function err(field) {
  const e = errors.value[field]
  return e ? [].concat(e) : []
}

async function submit() {
  errors.value = {}
  loading.value = true

  try {
    await auth.signup(form)
    router.push({ name: 'login', query: { registered: '1' } })
  } catch (error) {
    errors.value = error.response?.data || {
      non_field_errors: 'Could not sign up. Is the server running?',
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="auth-wrapper">
    <a class="logo auth-logo">TaskFlow<span>.</span></a>

    <div class="auth-card">
      <h1 class="auth-title">Create your account</h1>
      <p class="auth-subtitle">Sign up to start organizing your tasks.</p>

      <form @submit.prevent="submit">
        <p v-for="e in err('non_field_errors')" :key="e" class="auth-error">
          {{ e }}
        </p>

        <div class="form-group">
          <label for="username">Username</label>
          <input
            id="username"
            v-model="form.username"
            type="text"
            placeholder="Choose a username"
            required
          />
          <p v-for="e in err('username')" :key="e" class="field-error">
            {{ e }}
          </p>
        </div>

        <div class="form-group">
          <label for="password">Password</label>
          <input
            id="password"
            v-model="form.password"
            type="password"
            placeholder="Create a password"
            required
          />
          <p v-for="e in err('password')" :key="e" class="field-error">
            {{ e }}
          </p>
        </div>

        <div class="form-group">
          <label for="secret~+removed">Confirm password</label>
          <input
            id="password2"
            v-model="form.password2"
            type="password"
            placeholder="Confirm your password"
            required
          />
          <p v-for="e in err('secret~+removed')" :key="e" class="field-error">
            {{ e }}
          </p>
        </div>

        <button type="submit" class="primary-btn auth-submit" :disabled="loading">
          {{ loading ? 'Creating account...' : 'Sign Up' }}
        </button>
      </form>

      <p class="auth-switch">
        Already have an account?
        <RouterLink :to="{ name: 'login' }">Log in</RouterLink>
      </p>
    </div>

    <p class="auth-footer">TaskFlow &copy; 2026. Stay productive.</p>
  </div>
</template>