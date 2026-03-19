<template>
  <div class="task-detail-container">
    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else-if="task" class="task-detail">
      <div class="detail-header">
        <button @click="goBack" class="btn-back">← 返回</button>
        <div class="header-actions">
          <button @click="toggleEdit" class="btn-edit">
            {{ isEditing ? '取消' : '编辑' }}
          </button>
          <button @click="deleteTask" class="btn-delete">删除</button>
        </div>
      </div>

      <div v-if="!isEditing" class="detail-content">
        <h1 class="task-title">{{ task.title }}</h1>
        <div class="task-meta">
          <span :class="['status-badge', `status-${task.status}`]">
            {{ statusText }}
          </span>
          <span :class="['priority-badge', `priority-${task.priority}`]">
            优先级: {{ priorityText }}
          </span>
        </div>
        <div class="task-description">
          <h3>描述</h3>
          <p>{{ task.description || '暂无描述' }}</p>
        </div>
        <div class="task-dates">
          <p><strong>创建时间:</strong> {{ formatDate(task.created_at) }}</p>
          <p><strong>更新时间:</strong> {{ formatDate(task.updated_at) }}</p>
          <p v-if="task.due_date">
            <strong>截止时间:</strong> {{ formatDate(task.due_date) }}
          </p>
        </div>
      </div>

      <div v-else class="edit-form">
        <form @submit.prevent="updateTask">
          <div class="form-group">
            <label>标题 *</label>
            <input v-model="editForm.title" type="text" required />
          </div>
          <div class="form-group">
            <label>描述</label>
            <textarea v-model="editForm.description" rows="4"></textarea>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>状态</label>
              <select v-model="editForm.status">
                <option value="pending">待处理</option>
                <option value="in_progress">进行中</option>
                <option value="completed">已完成</option>
              </select>
            </div>
            <div class="form-group">
              <label>优先级</label>
              <select v-model="editForm.priority">
                <option value="low">低</option>
                <option value="medium">中</option>
                <option value="high">高</option>
              </select>
            </div>
          </div>
          <div class="form-group">
            <label>截止时间</label>
            <input v-model="editForm.due_date" type="datetime-local" />
          </div>
          <div class="form-actions">
            <button type="submit" class="btn-primary">保存</button>
          </div>
        </form>
      </div>
    </div>

    <div v-else class="error-state">
      <p>任务不存在或已被删除</p>
      <button @click="goBack" class="btn-back">返回列表</button>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { api } from '../api'

const route = useRoute()
const router = useRouter()

const task = ref(null)
const loading = ref(true)
const isEditing = ref(false)

const editForm = ref({
  title: '',
  description: '',
  status: 'pending',
  priority: 'medium',
  due_date: ''
})

const statusText = computed(() => {
  const statusMap = {
    pending: '待处理',
    in_progress: '进行中',
    completed: '已完成'
  }
  return statusMap[task.value?.status] || task.value?.status
})

const priorityText = computed(() => {
  const priorityMap = {
    low: '低',
    medium: '中',
    high: '高'
  }
  return priorityMap[task.value?.priority] || task.value?.priority
})

const formatDate = (dateString) => {
  const date = new Date(dateString)
  return date.toLocaleString('zh-CN')
}

const loadTask = async () => {
  loading.value = true
  try {
    task.value = await api.getTask(route.params.id)
  } catch (error) {
    console.error('加载任务失败:', error)
    task.value = null
  } finally {
    loading.value = false
  }
}

const toggleEdit = () => {
  if (isEditing.value) {
    isEditing.value = false
  } else {
    editForm.value = {
      title: task.value.title,
      description: task.value.description || '',
      status: task.value.status,
      priority: task.value.priority,
      due_date: task.value.due_date 
        ? new Date(task.value.due_date).toISOString().slice(0, 16)
        : ''
    }
    isEditing.value = true
  }
}

const updateTask = async () => {
  try {
    const taskData = { ...editForm.value }
    if (taskData.due_date) {
      taskData.due_date = new Date(taskData.due_date).toISOString()
    }
    
    task.value = await api.updateTask(route.params.id, taskData)
    isEditing.value = false
  } catch (error) {
    console.error('更新任务失败:', error)
  }
}

const deleteTask = async () => {
  if (confirm('确定要删除这个任务吗？')) {
    try {
      await api.deleteTask(route.params.id)
      router.push('/')
    } catch (error) {
      console.error('删除任务失败:', error)
    }
  }
}

const goBack = () => {
  router.push('/')
}

onMounted(() => {
  loadTask()
})
</script>

<style scoped>
.task-detail-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 2rem;
}

.loading {
  text-align: center;
  padding: 3rem;
  color: #666;
}

.error-state {
  text-align: center;
  padding: 3rem;
}

.detail-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.btn-back {
  background-color: #fff;
  border: 1px solid #ddd;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 0.9rem;
}

.header-actions {
  display: flex;
  gap: 0.75rem;
}

.btn-edit {
  background-color: #4a90e2;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
}

.btn-delete {
  background-color: #e74c3c;
  color: white;
  border: none;
  padding: 0.5rem 1rem;
  border-radius: 6px;
  cursor: pointer;
}

.detail-content {
  background-color: #fff;
  border-radius: 12px;
  padding: 2rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.task-title {
  font-size: 2rem;
  color: #333;
  margin: 0 0 1.5rem 0;
}

.task-meta {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
}

.status-badge {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 500;
}

.status-pending {
  background-color: #e3f2fd;
  color: #1976d2;
}

.status-in_progress {
  background-color: #fff3e0;
  color: #f57c00;
}

.status-completed {
  background-color: #e8f5e9;
  color: #2e7d32;
}

.priority-badge {
  padding: 0.5rem 1rem;
  border-radius: 20px;
  font-size: 0.9rem;
  font-weight: 500;
}

.priority-low {
  background-color: #e8f5e9;
  color: #2e7d32;
}

.priority-medium {
  background-color: #fff3e0;
  color: #f57c00;
}

.priority-high {
  background-color: #ffebee;
  color: #d32f2f;
}

.task-description {
  margin-bottom: 2rem;
}

.task-description h3 {
  color: #555;
  margin-bottom: 0.75rem;
}

.task-description p {
  color: #666;
  line-height: 1.6;
  margin: 0;
}

.task-dates {
  color: #888;
  font-size: 0.9rem;
}

.task-dates p {
  margin: 0.5rem 0;
}

.edit-form {
  background-color: #fff;
  border-radius: 12px;
  padding: 2rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.form-group {
  margin-bottom: 1.25rem;
}

.form-group label {
  display: block;
  margin-bottom: 0.5rem;
  color: #555;
  font-weight: 500;
}

.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  box-sizing: border-box;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 1rem;
}

.form-actions {
  margin-top: 1.5rem;
}

.btn-primary {
  width: 100%;
  padding: 0.875rem;
  background-color: #4a90e2;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1rem;
  font-weight: 500;
}

@media (max-width: 768px) {
  .task-detail-container {
    padding: 1rem;
  }
  
  .detail-header {
    flex-direction: column;
    gap: 1rem;
    align-items: stretch;
  }
  
  .header-actions {
    justify-content: flex-end;
  }
  
  .task-meta {
    flex-direction: column;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
