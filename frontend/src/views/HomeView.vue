<script setup>
import { ref } from 'vue'
import api from '../api/axios'

const message = ref('Click the button to test the API connection.')

async function testApi() {
  message.value = 'Testing...'

  try {
    await api.get('/tasks/')
    message.value = 'Connected. API replied OK.'
  } catch (error) {
    if (error.response) {
      message.value =
        'Connected. Server replied with status ' +
        error.response.status +
        (error.response.status === 401
          ? ' (expected, you are not logged in).'
          : '.')
    } else {
      message.value =
        'Network error. Is Django running? Check CORS settings.'
    }
  }
}
</script>

<template>
  <div class="auth-wrapper">
    <a class="logo auth-logo">TaskFlow<span>.</span></a>

    <div class="auth-card">
      <h1 class="auth-title">Vue is running</h1>
      <p class="auth-subtitle">{{ message }}</p>

      <button class="primary-btn auth-submit" @click="testApi">
        Test API connection
      </button>
    </div>
  </div>
</template>