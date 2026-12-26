<script setup>
import { computed } from 'vue'
import { RouterLink, RouterView, useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const auth = useAuthStore()
const route = useRoute()
const router = useRouter()

const initial = computed(() =>
  (auth.username || '?').charAt(0).toUpperCase()
)

async function logout() {
  await auth.logout()
  router.push({ name: 'login', query: { loggedOut: '1' } })
}
</script>

<template>
  <div class="app-container">
    <aside class="sidebar">
      <!-- Profile + brand: opens the Add Task page -->
      <RouterLink :to="{ name: 'task-new' }" class="brand">
        <span class="avatar">{{ initial }}</span>

        <span class="brand-text">
          <span class="brand-name">TaskFlow<span class="dot">.</span></span>
          <span class="brand-user">{{ auth.username }}</span>
        </span>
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

      <!-- Logout pinned to the bottom -->
      <button type="button" class="logout-btn sidebar-logout" @click="logout">
        <svg
          width="18"
          height="18"
          viewBox="0 0 24 24"
          fill="none"
          stroke="currentColor"
          stroke-width="2"
          stroke-linecap="round"
          stroke-linejoin="round"
        >
          <path d="M9 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h4" />
          <polyline points="16 17 21 12 16 7" />
          <line x1="21" y1="12" x2="9" y2="12" />
        </svg>
        <span>Logout</span>
      </button>
    </aside>

    <main class="main-content">
      <header class="topbar">
        <div class="topbar-content">
          <div>
            <p class="welcome-text">YOUR PERSONAL WORKSPACE</p>
            <h2>{{ route.meta.title }}</h2>
          </div>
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