<template>
  <div class="dashboard">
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
      <h1>欢迎回来，{{ user?.name || '用户' }}</h1>
      <p class="subtitle">今天也要专注哦！</p>

      <div class="stats-grid">
        <div class="stat-card">
          <div class="stat-icon">🔥</div>
          <div class="stat-info">
            <div class="stat-value">{{ user?.current_streak || 0 }}</div>
            <div class="stat-label">连续天数</div>
          </div>
        </div>

        <div class="stat-card">
          <div class="stat-icon">✅</div>
          <div class="stat-info">
            <div class="stat-value">{{ user?.total_tasks_completed || 0 }}</div>
            <div class="stat-label">已完成任务</div>
          </div>
        </div>

        <div class="stat-card">
          <div class="stat-icon">⭐</div>
          <div class="stat-info">
            <div class="stat-value">{{ user?.total_points || 0 }}</div>
            <div class="stat-label">积分</div>
          </div>
        </div>

        <div class="stat-card">
          <div class="stat-icon">📊</div>
          <div class="stat-info">
            <div class="stat-value">Lv.{{ user?.level || 1 }}</div>
            <div class="stat-label">等级</div>
          </div>
        </div>
      </div>

      <div class="quick-actions">
        <h2>快速开始</h2>
        <div class="action-buttons">
          <NuxtLink to="/board" class="action-btn">
            <span class="action-icon">📋</span>
            <span>任务看板</span>
          </NuxtLink>
          <button class="action-btn" @click="startPomodoro">
            <span class="action-icon">🍅</span>
            <span>开始番茄钟</span>
          </button>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup lang="ts">
import { useAuthStore } from '~/stores/auth'

definePageMeta({
  middleware: 'auth',
})

const authStore = useAuthStore()
const router = useRouter()

const user = computed(() => authStore.user)

onMounted(async () => {
  if (authStore.isAuthenticated) {
    await authStore.fetchUser()
  }
})

function handleLogout() {
  authStore.logout()
  router.push('/login')
}

function startPomodoro() {
  // TODO: 实现番茄钟功能
  alert('番茄钟功能即将上线！')
}
</script>

<style scoped>
.dashboard {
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
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

h1 {
  font-size: 2rem;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.subtitle {
  color: #6b7280;
  margin-bottom: 2rem;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 1.5rem;
  margin-bottom: 3rem;
}

.stat-card {
  display: flex;
  align-items: center;
  gap: 1rem;
  padding: 1.5rem;
  background: white;
  border-radius: 1rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.stat-icon {
  font-size: 2rem;
}

.stat-value {
  font-size: 1.5rem;
  font-weight: 700;
  color: #1f2937;
}

.stat-label {
  color: #6b7280;
  font-size: 0.875rem;
}

.quick-actions h2 {
  font-size: 1.5rem;
  color: #1f2937;
  margin-bottom: 1rem;
}

.action-buttons {
  display: flex;
  gap: 1rem;
}

.action-btn {
  display: flex;
  align-items: center;
  gap: 0.75rem;
  padding: 1rem 1.5rem;
  background: white;
  border: 2px solid #e5e7eb;
  border-radius: 1rem;
  color: #374151;
  font-size: 1rem;
  font-weight: 500;
  cursor: pointer;
  text-decoration: none;
  transition: all 0.2s;
}

.action-btn:hover {
  border-color: #10b981;
  color: #10b981;
}

.action-icon {
  font-size: 1.5rem;
}
</style>
