<script setup>
import { RouterLink, RouterView, useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

async function logout() {
  await auth.logout()
  router.push({ name: 'login', query: { loggedOut: '1' } })
}
</script>

<template>
  <div class="app-container">
    <aside class="sidebar">
      <RouterLink :to="{ name: 'tasks' }" class="logo">
        TaskFlow<span>.</span>
      </RouterLink>

      <p class="menu-label">WORKSPACE</p>

      <nav class="sidebar-nav">
        <RouterLink :to="{ name: 'task-new' }" class="nav-link">
          <span class="nav-icon">＋</span>
          <span>Add Task</span>
        </RouterLink>

        <RouterLink :to="{ name: 'tasks' }" class="nav-link">
          <span class="nav-icon">☷</span>
          <span>My Tasks</span>
        </RouterLink>
      </nav>

      <div class="user-box">
        <p class="user-name">👤 {{ auth.username }}</p>
        <button type="button" class="logout-btn" @click="logout">
          Logout
        </button>
      </div>

      <div class="sidebar-footer">
        <div class="footer-icon">✓</div>
        <p>Stay organized.</p>
        <p>Get things done.</p>
      </div>
    </aside>

    <main class="main-content">
      <header class="topbar">
        <div class="topbar-content">
          <div>
            <p class="welcome-text">YOUR PERSONAL WORKSPACE</p>
            <h2>{{ route.meta.title }}</h2>
          </div>

          <button type="button" class="back-button" @click="router.back()">
            ← Back
          </button>
        </div>
      </header>

      <section class="page-content">
        <RouterView :key="route.fullPath" />
      </section>

      <footer class="main-footer">
        TaskFlow &copy; 2026. Stay productive.
      </footer>
    </main>
  </div>
</template>