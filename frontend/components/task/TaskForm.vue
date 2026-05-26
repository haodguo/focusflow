<template>
  <div class="task-form-overlay" @click.self="$emit('close')">
    <div class="task-form">
      <h2>{{ isEditing ? '编辑任务' : '新建任务' }}</h2>

      <form @submit.prevent="handleSubmit">
        <div class="form-group">
          <label>任务标题</label>
          <input
            v-model="form.title"
            type="text"
            placeholder="输入任务标题"
            required
            autofocus
          />
        </div>

        <div class="form-group">
          <label>描述（可选）</label>
          <textarea
            v-model="form.description"
            placeholder="添加任务描述"
            rows="3"
          />
        </div>

        <div class="form-row">
          <div class="form-group">
            <label>优先级</label>
            <select v-model="form.priority">
              <option :value="1">高</option>
              <option :value="2">中</option>
              <option :value="3">低</option>
            </select>
          </div>

          <div class="form-group">
            <label>预计时间（分钟）</label>
            <input
              v-model.number="form.estimated_minutes"
              type="number"
              min="1"
              placeholder="30"
            />
          </div>
        </div>

        <div class="form-group">
          <label>截止日期（可选）</label>
          <input
            v-model="form.due_date"
            type="datetime-local"
          />
        </div>

        <div class="form-group">
          <label>标签</label>
          <div class="tags-input">
            <div class="tags-list">
              <span v-for="tag in form.tags" :key="tag" class="tag">
                {{ tag }}
                <button type="button" @click="removeTag(tag)">×</button>
              </span>
            </div>
            <input
              v-model="newTag"
              type="text"
              placeholder="输入标签后回车"
              @keydown.enter.prevent="addTag"
            />
          </div>
        </div>

        <div class="form-actions">
          <button type="button" class="btn btn-secondary" @click="$emit('close')">
            取消
          </button>
          <button type="submit" class="btn btn-primary" :disabled="submitting">
            {{ submitting ? '保存中...' : (isEditing ? '保存' : '创建') }}
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
interface Task {
  id?: string
  title: string
  description?: string
  priority: number
  estimated_minutes?: number
  due_date?: string
  tags: string[]
}

const props = defineProps<{
  task?: Task | null
}>()

const emit = defineEmits<{
  close: []
  submit: [data: any]
}>()

const isEditing = computed(() => !!props.task?.id)

const form = reactive({
  title: props.task?.title || '',
  description: props.task?.description || '',
  priority: props.task?.priority || 3,
  estimated_minutes: props.task?.estimated_minutes || null as number | null,
  due_date: props.task?.due_date ? new Date(props.task.due_date).toISOString().slice(0, 16) : '',
  tags: props.task?.tags ? [...props.task.tags] : [],
})

const newTag = ref('')
const submitting = ref(false)

function addTag() {
  const tag = newTag.value.trim()
  if (tag && !form.tags.includes(tag)) {
    form.tags.push(tag)
  }
  newTag.value = ''
}

function removeTag(tag: string) {
  form.tags = form.tags.filter((t) => t !== tag)
}

async function handleSubmit() {
  submitting.value = true
  try {
    const data = {
      ...form,
      due_date: form.due_date ? new Date(form.due_date).toISOString() : null,
    }
    emit('submit', data)
  } finally {
    submitting.value = false
  }
}
</script>

<style scoped>
.task-form-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 100;
}

.task-form {
  width: 100%;
  max-width: 500px;
  background: white;
  border-radius: 1rem;
  padding: 2rem;
  max-height: 90vh;
  overflow-y: auto;
}

h2 {
  font-size: 1.5rem;
  color: #1f2937;
  margin-bottom: 1.5rem;
}

.form-group {
  margin-bottom: 1.25rem;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

label {
  display: block;
  margin-bottom: 0.5rem;
  font-weight: 500;
  color: #374151;
  font-size: 0.875rem;
}

input,
textarea,
select {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  font-size: 1rem;
}

input:focus,
textarea:focus,
select:focus {
  outline: none;
  border-color: #10b981;
  box-shadow: 0 0 0 3px rgba(16, 185, 129, 0.1);
}

.tags-input {
  border: 1px solid #d1d5db;
  border-radius: 0.5rem;
  padding: 0.5rem;
}

.tags-list {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.5rem;
}

.tag {
  display: flex;
  align-items: center;
  gap: 0.25rem;
  padding: 0.25rem 0.5rem;
  background: #f3f4f6;
  border-radius: 9999px;
  font-size: 0.875rem;
}

.tag button {
  background: none;
  border: none;
  color: #6b7280;
  cursor: pointer;
  font-size: 1rem;
}

.tags-input input {
  border: none;
  padding: 0.25rem;
}

.tags-input input:focus {
  box-shadow: none;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 1rem;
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

.btn-secondary {
  background-color: #f3f4f6;
  color: #374151;
}

.btn-secondary:hover {
  background-color: #e5e7eb;
}

.btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}
</style>
