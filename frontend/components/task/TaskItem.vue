<template>
  <div class="task-item" :class="{ 'task-done': task.status === 'done' }">
    <div class="task-checkbox">
      <input
        type="checkbox"
        :checked="task.status === 'done'"
        @change="$emit('toggle', task.id)"
      />
    </div>

    <div class="task-content" @click="$emit('edit', task)">
      <div class="task-title">{{ task.title }}</div>
      <div class="task-meta">
        <span class="task-priority" :class="priorityClass">
          {{ priorityLabel }}
        </span>
        <span v-if="task.due_date" class="task-due">
          {{ formatDate(task.due_date) }}
        </span>
        <span v-if="task.estimated_minutes" class="task-time">
          {{ task.estimated_minutes }}分钟
        </span>
      </div>
      <div v-if="task.tags.length" class="task-tags">
        <span v-for="tag in task.tags" :key="tag" class="tag">{{ tag }}</span>
      </div>
    </div>

    <div class="task-actions">
      <button class="btn-delete" @click="$emit('delete', task.id)">×</button>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Task {
  id: string
  title: string
  status: string
  priority: number
  due_date: string | null
  estimated_minutes: number | null
  tags: string[]
}

const props = defineProps<{
  task: Task
}>()

defineEmits<{
  toggle: [id: string]
  edit: [task: Task]
  delete: [id: string]
}>()

const priorityClass = computed(() => {
  switch (props.task.priority) {
    case 1: return 'priority-high'
    case 2: return 'priority-medium'
    default: return 'priority-low'
  }
})

const priorityLabel = computed(() => {
  switch (props.task.priority) {
    case 1: return '高'
    case 2: return '中'
    default: return '低'
  }
})

function formatDate(date: string) {
  return new Date(date).toLocaleDateString('zh-CN', { month: 'short', day: 'numeric' })
}
</script>

<style scoped>
.task-item {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 1rem;
  background: white;
  border-radius: 0.75rem;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: all 0.2s;
}

.task-item:hover {
  box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
}

.task-done {
  opacity: 0.6;
}

.task-done .task-title {
  text-decoration: line-through;
}

.task-checkbox input {
  width: 1.25rem;
  height: 1.25rem;
  accent-color: #10b981;
  margin-top: 0.25rem;
}

.task-content {
  flex: 1;
  cursor: pointer;
}

.task-title {
  font-weight: 500;
  color: #1f2937;
  margin-bottom: 0.25rem;
}

.task-meta {
  display: flex;
  gap: 0.75rem;
  font-size: 0.875rem;
  color: #6b7280;
}

.task-priority {
  padding: 0.125rem 0.5rem;
  border-radius: 9999px;
  font-size: 0.75rem;
}

.priority-high {
  background: #fef2f2;
  color: #ef4444;
}

.priority-medium {
  background: #fffbeb;
  color: #f59e0b;
}

.priority-low {
  background: #f0fdf4;
  color: #22c55e;
}

.task-tags {
  display: flex;
  gap: 0.5rem;
  margin-top: 0.5rem;
}

.tag {
  padding: 0.125rem 0.5rem;
  background: #f3f4f6;
  border-radius: 9999px;
  font-size: 0.75rem;
  color: #6b7280;
}

.task-actions {
  display: flex;
  gap: 0.5rem;
}

.btn-delete {
  width: 1.5rem;
  height: 1.5rem;
  display: flex;
  align-items: center;
  justify-content: center;
  background: none;
  border: none;
  color: #9ca3af;
  font-size: 1.25rem;
  cursor: pointer;
  border-radius: 0.25rem;
}

.btn-delete:hover {
  background: #fef2f2;
  color: #ef4444;
}
</style>
