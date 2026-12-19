<script setup>
import { ref, onMounted } from 'vue'
import { RouterLink } from 'vue-router'
import api from '../api/axios'

const tasks = ref([])
const loading = ref(true)
const errorMessage = ref('')
const taskToDelete = ref(null)

async function loadTasks() {
  try {
    const { data } = await api.get('/tasks/')
    tasks.value = data
  } catch (error) {
    errorMessage.value = 'Could not load tasks.'
  } finally {
    loading.value = false
  }
}

async function toggleTask(task) {
  try {
    const { data } = await api.post(`/tasks/${task.id}/toggle/`)
    task.is_completed = data.is_completed
  } catch (error) {
    errorMessage.value = 'Could not update the task.'
  }
}

async function confirmDelete() {
  const id = taskToDelete.value.id

  try {
    await api.delete(`/tasks/${id}/`)
    tasks.value = tasks.value.filter((task) => task.id !== id)
  } catch (error) {
    errorMessage.value = 'Could not delete the task.'
  }

  taskToDelete.value = null
}

onMounted(loadTasks)
</script>

<template>
  <h1 class="page-title">Your Tasks</h1>

  <p class="page-description">
    View and manage all your tasks in one place.
  </p>

  <p v-if="errorMessage" class="auth-error">{{ errorMessage }}</p>

  <p v-if="loading" class="page-description">Loading tasks...</p>

  <div v-else class="task-list">
    <div v-for="task in tasks" :key="task.id" class="task-card">
      <div class="task-info">
        <h3 :class="{ completed: task.is_completed }">{{ task.title }}</h3>

        <p v-if="task.description">{{ task.description }}</p>

        <span class="priority">{{ task.priority }} Priority</span>

        <p v-if="task.due_date">Due date: {{ task.due_date }}</p>
      </div>

      <div class="task-actions">
        <label class="completion-label">
          <input
            type="checkbox"
            :checked="task.is_completed"
            @change="toggleTask(task)"
          />
          Done
        </label>

        <RouterLink
          :to="{ name: 'task-edit', params: { id: task.id } }"
          class="action-link edit-link"
        >
          Edit
        </RouterLink>

        <button
          type="button"
          class="action-link delete-link"
          @click="taskToDelete = task"
        >
          Delete
        </button>
      </div>
    </div>

    <div v-if="tasks.length === 0" class="empty-state">
      <h3>No tasks yet!</h3>
      <p>Create your first task to get started.</p>
    </div>
  </div>

  <!-- Delete confirmation modal -->
  <div
    v-if="taskToDelete"
    class="modal-overlay"
    @click.self="taskToDelete = null"
  >
    <div class="modal-box">
      <h3>Delete this task?</h3>

      <p>
        Are you sure you want to delete this task?
        This action cannot be undone.
      </p>

      <div class="modal-actions">
        <button type="button" class="cancel-btn" @click="taskToDelete = null">
          Cancel
        </button>

        <button type="button" class="confirm-delete-btn" @click="confirmDelete">
          Yes, Delete
        </button>
      </div>
    </div>
  </div>
</template>