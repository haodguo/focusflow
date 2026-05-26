<template>
  <div class="decompose-input">
    <h3>AI 任务分解</h3>
    <p class="hint">告诉 AI 你需要做什么，它会帮你分解成小步骤</p>

    <form @submit.prevent="handleDecompose">
      <div class="form-group">
        <label>任务描述</label>
        <input
          v-model="task"
          type="text"
          placeholder="例如：写一篇论文"
          required
        />
      </div>

      <div class="form-group">
        <label>你现在在做什么？（可选）</label>
        <input
          v-model="currentState"
          type="text"
          placeholder="例如：在床上玩手机"
        />
      </div>

      <button type="submit" class="btn btn-primary" :disabled="loading">
        {{ loading ? '分析中...' : '开始分解' }}
      </button>
    </form>
  </div>
</template>

<script setup lang="ts">
const emit = defineEmits<{
  decompose: [task: string, currentState: string]
}>()

const task = ref('')
const currentState = ref('')
const loading = ref(false)

async function handleDecompose() {
  loading.value = true
  try {
    emit('decompose', task.value, currentState.value)
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.decompose-input {
  background: white;
  padding: 1.5rem;
  border-radius: 1rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

h3 {
  font-size: 1.25rem;
  color: #1f2937;
  margin-bottom: 0.5rem;
}

.hint {
  color: #6b7280;
  font-size: 0.875rem;
  margin-bottom: 1.5rem;
}

.form-group {
  margin-bottom: 1rem;
}

label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: #374151;
  font-size: 0.875rem;
}

input {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  font-size: 1rem;
}

input:focus {
  outline: none;
  border-color: #10b981;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1);
}

.btn {
  width: 100%;
  padding: 0.75rem;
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
