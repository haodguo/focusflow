<template>
  <div class="container">
    <h1>FocusFlow</h1>
    <p>个人超级工作流应用</p>
    <p>针对拖延症和ADHD人群的效率工具</p>
    <div class="actions">
      <NuxtLink
        to="/login"
        class="btn btn-primary"
      >
        登录
      </NuxtLink>
      <NuxtLink
        to="/register"
        class="btn btn-secondary"
      >
        注册
      </NuxtLink>
    </div>
  </div>
</template>

<style scoped>
.container {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  text-align: center;
  padding: 2rem;
}

h1 {
  font-size: 3rem;
  color: #10b981;
  margin-bottom: 1rem;
}

p {
  font-size: 1.2rem;
  color: #6b7280;
  margin-bottom: 0.5rem;
}

.actions {
  display: flex;
  gap: 1rem;
  margin-top: 2rem;
}

.btn {
  padding: 0.75rem 1.5rem;
  border-radius: 0.5rem;
  text-decoration: none;
  font-weight: 500;
  transition: all 0.2s;
}

.btn-primary {
  background-color: #10b981;
  color: white;
}

.btn-primary:hover {
  background-color: #059669;
}

.btn-secondary {
  background-color: #f3f4f6;
  color: #374151;
}

.btn-secondary:hover {
  background-color: #e5e7eb;
}
</style>
