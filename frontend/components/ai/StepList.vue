<template>
  <div class="step-list">
    <div v-if="steps.length === 0" class="empty">
      <p>还没有分解步骤</p>
    </div>

    <div v-else>
      <div class="steps-header">
        <h3>分解步骤</h3>
        <span class="total-time">预计 {{ totalMinutes }} 分钟</span>
      </div>

      <div class="steps">
        <div
          v-for="(step, index) in steps"
          :key="index"
          class="step-item"
          :class="{ 'step-done': step.done }"
        >
          <div class="step-checkbox">
            <input
              type="checkbox"
              v-model="step.done"
              @change="$emit('toggle', index)"
            />
          </div>

          <div class="step-content">
            <div class="step-title">{{ step.title }}</div>
            <div class="step-meta">
              <span class="step-time">{{ step.estimated_minutes }}分钟</span>
              <span v-if="step.description" class="step-desc">{{ step.description }}</span>
            </div>
          </div>
        </div>
      </div>

      <div v-if="encouragement" class="encouragement">
        {{ encouragement }}
      </div>

      <div class="actions">
        <button class="btn btn-secondary" @click="$emit('addToTasks')">
          添加到任务列表
        </button>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Step {
  title: string
  estimated_minutes: number
  description?: string
  done: boolean
}

const props = defineProps<{
  steps: Step[]
  encouragement?: string
}>()

defineEmits<{
  toggle: [index: number]
  addToTasks: []
}>()

const totalMinutes = computed(() =>
  props.steps.reduce((sum, step) => sum + step.estimated_minutes, 0)
)
</script>

<style scoped>
.step-list {
  background: white;
  padding: 1.5rem;
  border-radius: 1rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.empty {
  text-align: center;
  padding: 2rem;
  color: #6b7280;
}

.steps-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 1rem;
}

h3 {
  font-size: 1.25rem;
  color: #1f2937;
}

.total-time {
  color: #6b7280;
  font-size: 0.875rem;
}

.steps {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.step-item {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 0.75rem;
  background: #f9fafb;
  border-radius: 0.75rem;
  transition: all 0.2s;
}

.step-done {
  opacity: 0.6;
}

.step-done .step-title {
  text-decoration: line-through;
}

.step-checkbox input {
  width: 1.25rem;
  height: 1.25rem;
  accent-color: #10b981;
  margin-top: 0.25rem;
}

.step-content {
  flex: 1;
}

.step-title {
  font-weight: 500;
  color: #1f2937;
  margin-bottom: 0.25rem;
}

.step-meta {
  display: flex;
  gap: 0.75rem;
  font-size: 0.875rem;
  color: #6b7280;
}

.step-time {
  background: #e5e7eb;
  padding: 0.125rem 0.5rem;
  border-radius: 9999px;
}

.encouragement {
  margin-top: 1.5rem;
  padding: 1rem;
  background: #f0fdf4;
  border-radius: 0.75rem;
  color: #166534;
  font-style: italic;
}

.actions {
  margin-top: 1.5rem;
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

.btn-secondary {
  background-color: #f3f4f6;
  color: #374151;
}

.btn-secondary:hover {
  background-color: #e5e7eb;
}
</style>
