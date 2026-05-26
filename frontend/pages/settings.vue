<template>
  <div class="settings-page">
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
      <h1>设置</h1>

      <div class="settings-section">
        <h2>专注设置</h2>
        <div class="setting-item">
          <label>专注时长（分钟）</label>
          <input
            v-model.number="settings.focus_duration_minutes"
            type="number"
            min="5"
            max="120"
          />
        </div>

        <div class="setting-item">
          <label>休息时长（分钟）</label>
          <input
            v-model.number="settings.break_duration_minutes"
            type="number"
            min="1"
            max="30"
          />
        </div>

        <div class="setting-item">
          <label>开启通知</label>
          <input
            v-model="settings.notification_enabled"
            type="checkbox"
          />
        </div>
      </div>

      <div class="settings-section">
        <h2>个人信息</h2>
        <div class="setting-item">
          <label>姓名</label>
          <input
            v-model="profile.name"
            type="text"
          />
        </div>
      </div>

      <p v-if="success" class="success">{{ success }}</p>
      <p v-if="error" class="error">{{ error }}</p>

      <div class="actions">
        <button class="btn btn-primary" @click="saveSettings" :disabled="saving">
          {{ saving ? '保存中...' : '保存设置' }}
        </button>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '~/stores/auth'
import api from '~/services/api'

definePageMeta({
  middleware: 'auth',
})

const authStore = useAuthStore()
const router = useRouter()

const settings = reactive({
  focus_duration_minutes: 25,
  break_duration_minutes: 5,
  notification_enabled: true,
})

const profile = reactive({
  name: '',
})

const saving = ref(false)
const success = ref('')
const error = ref('')

onMounted(async () => {
  if (authStore.isAuthenticated) {
    await authStore.fetchUser()
    if (authStore.user) {
      settings.focus_duration_minutes = authStore.user.focus_duration_minutes
      settings.break_duration_minutes = authStore.user.break_duration_minutes
      settings.notification_enabled = authStore.user.notification_enabled
      profile.name = authStore.user.name
    }
  }
})

async function saveSettings() {
  saving.value = true
  success.value = ''
  error.value = ''

  try {
    await api.patch('/api/users/me/settings', settings)
    if (profile.name !== authStore.user?.name) {
      await api.patch('/api/users/me', { name: profile.name })
    }
    await authStore.fetchUser()
    success.value = '设置已保存'
  } catch (e: any) {
    error.value = e.response?.data?.detail || '保存失败'
  } finally {
    saving.value = false
  }
}

function handleLogout() {
  authStore.logout()
  router.push('/login')
}
</script>

<style scoped>
.settings-page {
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
}

h1 {
  font-size: 2rem;
  color: #1f2937;
  margin-bottom: 2rem;
}

.settings-section {
  background: white;
  padding: 1.5rem;
  border-radius: 1rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  margin-bottom: 1.5rem;
}

.settings-section h2 {
  font-size: 1.25rem;
  color: #1f2937;
  margin-bottom: 1rem;
}

.setting-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 1rem 0;
  border-bottom: 1px solid #f3f4f6;
}

.setting-item:last-child {
  border-bottom: none;
}

.setting-item label {
  font-weight: 500;
  color: #374151;
}

.setting-item input[type="number"],
.setting-item input[type="text"] {
  width: 120px;
  padding: 0.5rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  text-align: center;
}

.setting-item input[type="checkbox"] {
  width: 1.25rem;
  height: 1.25rem;
  accent-color: #10b981;
}

.success {
  color: #10b981;
  margin-bottom: 1rem;
}

.error {
  color: #ef4444;
  margin-bottom: 1rem;
}

.actions {
  margin-top: 2rem;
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

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
