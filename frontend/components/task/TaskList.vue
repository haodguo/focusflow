<template>
  <div class="task-list">
    <div v-if="loading" class="loading">加载中...</div>

    <div v-else-if="tasks.length === 0" class="empty">
      <p>还没有任务</p>
      <p class="hint">点击上方按钮创建第一个任务</p>
    </div>

    <TaskItem
      v-for="task in tasks"
      :key="task.id"
      :task="task"
      @toggle="handleToggle"
      @edit="handleEdit"
      @delete="handleDelete"
    />
  </div>
</template>

<script setup lang="ts">
import { useTaskStore } from '~/stores/task'

interface Task {
  id: string
  title: string
  status: string
  priority: number
  due_date: string | null
  estimated_minutes: number | null
  tags: string[]
}

defineProps<{
  tasks: Task[]
  loading: boolean
}>()

const emit = defineEmits<{
  edit: [task: Task]
}>()

const taskStore = useTaskStore()

async function handleToggle(id: string) {
  const task = taskStore.tasks.find((t) => t.id === id)
  if (task) {
    const newStatus = task.status === 'done' ? 'todo' : 'done'
    await taskStore.updateTask(id, { status: newStatus })
  }
}

function handleEdit(task: Task) {
  emit('edit', task)
}

async function handleDelete(id: string) {
  if (confirm('确定要删除这个任务吗？')) {
    await taskStore.deleteTask(id)
  }
}
</script>

<style scoped>
.task-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.loading,
.empty {
  text-align: center;
  padding: 3rem;
  color: #6b7280;
}

.hint {
  font-size: 0.875rem;
  margin-top: 0.5rem;
}
</style>
