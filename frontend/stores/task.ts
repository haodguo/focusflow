import { defineStore } from 'pinia'
import api from '~/services/api'

interface Task {
  id: string
  title: string
  description: string
  priority: number
  status: string
  estimated_minutes: number
  actual_minutes: number
  due_date: string | null
  tags: string[]
  created_at: string
}

interface TaskState {
  tasks: Task[]
  currentTask: Task | null
  loading: boolean
}

export const useTaskStore = defineStore('task', {
  state: (): TaskState => ({
    tasks: [],
    currentTask: null,
    loading: false,
  }),

  actions: {
    async fetchTasks(params?: { status?: string; page?: number; limit?: number }) {
      this.loading = true
      try {
        const response = await api.get('/api/tasks', { params })
        this.tasks = response.items || response
        return response
      } finally {
        this.loading = false
      }
    },

    async createTask(task: Partial<Task>) {
      const response = await api.post('/api/tasks', task)
      this.tasks.unshift(response)
      return response
    },

    async updateTask(id: string, task: Partial<Task>) {
      const response = await api.patch(`/api/tasks/${id}`, task)
      const index = this.tasks.findIndex((t) => t.id === id)
      if (index !== -1) {
        this.tasks[index] = { ...this.tasks[index], ...response }
      }
      return response
    },

    async deleteTask(id: string) {
      await api.delete(`/api/tasks/${id}`)
      this.tasks = this.tasks.filter((t) => t.id !== id)
    },

    async completeTask(id: string) {
      const response = await api.post(`/api/tasks/${id}/complete`)
      const index = this.tasks.findIndex((t) => t.id === id)
      if (index !== -1) {
        this.tasks[index] = { ...this.tasks[index], status: 'done', ...response }
      }
      return response
    },
  },
})
