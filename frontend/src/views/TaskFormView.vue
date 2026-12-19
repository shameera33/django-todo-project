<script setup>
import { reactive, ref, computed, onMounted } from 'vue'
import { RouterLink, useRoute, useRouter } from 'vue-router'
import api from '../api/axios'

const route = useRoute()
const router = useRouter()

const taskId = route.params.id
const isEdit = computed(() => !!taskId)

const form = reactive({
  title: '',
  description: '',
  priority: 'Medium',
  due_date: '',
})

const errors = ref({})
const loading = ref(false)

function err(field) {
  const e = errors.value[field]
  return e ? [].concat(e) : []
}

onMounted(async () => {
  if (!isEdit.value) return

  try {
    const { data } = await api.get(`/tasks/${taskId}/`)

    form.title = data.title
    form.description = data.description
    form.priority = data.priority
    form.due_date = data.due_date || ''
  } catch (error) {
    router.push({ name: 'tasks' })
  }
})

async function submit() {
  errors.value = {}
  loading.value = true

  const payload = { ...form, due_date: form.due_date || null }

  try {
    if (isEdit.value) {
      await api.put(`/tasks/${taskId}/`, payload)
    } else {
      await api.post('/tasks/', payload)
    }

    router.push({ name: 'tasks' })
  } catch (error) {
    errors.value = error.response?.data || {
      non_field_errors: 'Could not save the task.',
    }
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <h1 class="page-title">
    {{ isEdit ? 'Update Your Task' : 'Create your next task' }}
  </h1>

  <p class="page-description">
    {{
      isEdit
        ? 'Make changes to your existing task details.'
        : 'Organize your work and stay productive. Add a task to get started.'
    }}
  </p>

  <div class="form-card">
    <form @submit.prevent="submit">
      <p v-for="e in err('non_field_errors')" :key="e" class="auth-error">
        {{ e }}
      </p>

      <div class="form-group">
        <label for="title">Task Title</label>
        <input
          id="title"
          v-model="form.title"
          type="text"
          placeholder="Enter task title"
        />
        <p v-for="e in err('title')" :key="e" class="field-error">{{ e }}</p>
      </div>

      <div class="form-group">
        <label for="description">Description</label>
        <textarea
          id="description"
          v-model="form.description"
          rows="4"
          placeholder="Describe your task"
        ></textarea>
        <p v-for="e in err('description')" :key="e" class="field-error">
          {{ e }}
        </p>
      </div>

      <div class="form-group">
        <label for="priority">Priority</label>
        <select id="priority" v-model="form.priority">
          <option value="Low">Low</option>
          <option value="Medium">Medium</option>
          <option value="High">High</option>
        </select>
        <p v-for="e in err('priority')" :key="e" class="field-error">
          {{ e }}
        </p>
      </div>

      <div class="form-group">
        <label for="due_date">Due Date</label>
        <input id="due_date" v-model="form.due_date" type="date" />
        <p v-for="e in err('due_date')" :key="e" class="field-error">
          {{ e }}
        </p>
      </div>

      <div class="form-actions">
        <RouterLink :to="{ name: 'tasks' }" class="secondary-button">
          Cancel
        </RouterLink>

        <button type="submit" class="primary-btn" :disabled="loading">
          {{ isEdit ? 'Save Changes' : '+ Create Task' }}
        </button>
      </div>
    </form>
  </div>
</template>