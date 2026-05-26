<template>
  <div class="board-page">
    <nav class="navbar">
      <div class="nav-brand">
        <NuxtLink to="/dashboard">FocusFlow</NuxtLink>
      </div>
      <div class="nav-links">
        <NuxtLink to="/dashboard">仪表盘</NuxtLink>
        <NuxtLink to="/board">看板</NuxtLink>
        <NuxtLink to="/settings">设置</NuxtLink>
        <button class="btn-logout" @click="handleLogout">退出</button>
      </div>
    </nav>

    <main class="content">
      <div class="board-header">
        <h1>任务看板</h1>
        <button class="btn btn-primary" @click="showForm = true">
          + 新建任务
        </button>
      </div>

      <div class="board-columns">
        <div class="column">
          <div class="column-header">
            <h2>待办</h2>
            <span class="count">{{ todoTasks.length }}</span>
          </div>
          <TaskList
            :tasks="todoTasks"
            :loading="loading"
            @edit="handleEdit"
          />
        </div>

        <div class="column">
          <div class="column-header">
            <h2>进行中</h2>
            <span class="count">{{ inProgressTasks.length }}</span>
          </div>
          <TaskList
            :tasks="inProgressTasks"
            :loading="loading"
            @edit="handleEdit"
          />
        </div>

        <div class="column">
          <div class="column-header">
            <h2>已完成</h2>
            <span class="count">{{ doneTasks.length }}</span>
          </div>
          <TaskList
            :tasks="doneTasks"
            :loading="loading"
            @edit="handleEdit"
          />
        </div>
      </div>
    </main>

    <TaskForm
      v-if="showForm"
      :task="editingTask"
      @close="closeForm"
      @submit="handleSubmit"
    />
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '~/stores/auth'
import { useTaskStore } from '~/stores/task'

definePageMeta({
  middleware: 'auth',
})

const authStore = useAuthStore()
const taskStore = useTaskStore()
const router = useRouter()

const showForm = ref(false)
const editingTask = ref(null)
const loading = ref(false)

const todoTasks = computed(() => taskStore.tasks.filter((t) => t.status === 'todo'))
const inProgressTasks = computed(() => taskStore.tasks.filter((t) => t.status === 'in_progress'))
const doneTasks = computed(() => taskStore.tasks.filter((t) => t.status === 'done'))

onMounted(async () => {
  loading.value = true
  try {
    await taskStore.fetchTasks()
  } finally {
    loading.value = false
  }
})

function handleEdit(task: any) {
  editingTask.value = task
  showForm.value = true
}

function closeForm() {
  showForm.value = false
  editingTask.value = null
}

async function handleSubmit(data: any) {
  if (editingTask.value?.id) {
    await taskStore.updateTask(editingTask.value.id, data)
  } else {
    await taskStore.createTask(data)
  }
  closeForm()
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.board-page {
  min-height: 100vh;
  background-color: #f9fafb;
}

.navbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 2rem;
  background: white;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.nav-brand a {
  font-size: 1.5rem;
  font-weight: 700;
  color: #10b981;
  text-decoration: none;
}

.nav-links {
  display: flex;
  align-items: center;
  gap: 1.5rem;
}

.nav-links a {
  color: #6b7280;
  text-decoration: none;
  font-weight: 500;
}

.nav-links a:hover {
  color: #10b981;
}

.btn-logout {
  padding: 0.5rem 1rem;
  background: #f3f4f6;
  border: none;
  border-radius: 0.5rem;
  color: #6b7280;
  cursor: pointer;
}

.btn-logout:hover {
  background: #e5e7eb;
}

.content {
  max-width: 1400px;
  margin: 0 auto;
  padding: 2rem;
}

.board-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 2rem;
}

h1 {
  font-size: 2rem;
  color: #1f2937;
}

.btn {
  padding: 0.75rem 1.5rem;
  border: none;
  border-radius: 0.5rem;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-primary {
  background-color: #10b981;
  color: white;
}

.btn-primary:hover {
  background-color: #059669;
}

.board-columns {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 1.5rem;
}

.column {
  background: #f3f4f6;
  border-radius: 1rem;
  padding: 1rem;
  min-height: 400px;
}

.column-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
  padding-bottom: 0.75rem;
  border-bottom: 2px solid #e5e7eb;
}

.column-header h2 {
  font-size: 1.125rem;
  color: #374151;
}

.count {
  background: #e5e7eb;
  padding: 0.25rem 0.75rem;
  border-radius: 9999px;
  font-size: 0.875rem;
  color: #6b7280;
}
</style>
