<template>
  <div class="decompose-page">
    <nav class="navbar">
      <div class="nav-brand">
        <NuxtLink to="/dashboard">FocusFlow</NuxtLink>
      </div>
      <div class="nav-links">
        <NuxtLink to="/dashboard">仪表盘</NuxtLink>
        <NuxtLink to="/board">看板</NuxtLink>
        <NuxtLink to="/decompose">AI 分解</NuxtLink>
        <NuxtLink to="/settings">设置</NuxtLink>
        <button class="btn-logout" @click="handleLogout">退出</button>
      </div>
    </nav>

    <main class="content">
      <DecomposeInput @decompose="handleDecompose" />

      <div v-if="loading" class="loading">
        <p>AI 正在分析任务...</p>
      </div>

      <StepList
        v-if="steps.length > 0"
        :steps="steps"
        :encouragement="encouragement"
        @toggle="handleToggle"
        @addToTasks="handleAddToTasks"
      />
    </main>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '~/stores/auth'
import { useTaskStore } from '~/stores/task'
import api from '~/services/api'

definePageMeta({
  middleware: 'auth',
})

const authStore = useAuthStore()
const taskStore = useTaskStore()
const router = useRouter()

const steps = ref([])
const encouragement = ref('')
const loading = ref(false)

async function handleDecompose(task: string, currentState: string) {
  loading.value = true
  steps.value = []
  encouragement.value = ''

  try {
    const result = await api.post('/api/ai/decompose', {
      task,
      current_state: currentState,
    })

    steps.value = (result.steps || []).map((step: any) => ({
      ...step,
      done: false,
    }))
    encouragement.value = result.encouragement || ''
  } catch (error: any) {
    alert(error.response?.data?.detail || '分解失败，请稍后再试')
  } finally {
    loading.value = false
  }
}

function handleToggle(index: number) {
  steps.value[index].done = !steps.value[index].done
}

async function handleAddToTasks() {
  const incompleteSteps = steps.value.filter((step: any) => !step.done)

  for (const step of incompleteSteps) {
    await taskStore.createTask({
      title: step.title,
      estimated_minutes: step.estimated_minutes,
      description: step.description,
      priority: 3,
      tags: ['AI分解'],
    })
  }

  alert(`已添加 ${incompleteSteps.length} 个任务到任务列表`)
  router.push('/board')
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.decompose-page {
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
  max-width: 600px;
  margin: 0 auto;
  padding: 2rem;
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.loading {
  text-align: center;
  padding: 2rem;
  color: #6b7280;
}
</style>
