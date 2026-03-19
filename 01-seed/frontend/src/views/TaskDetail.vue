<template>
  <div>
    <Header />
    <main class="main-content">
      <div class="container">
        <div v-if="loading" class="loading">加载中...</div>
        <div v-else-if="task" class="card task-detail">
          <div class="task-header">
            <h1>{{ task.title }}</h1>
            <div class="task-actions">
              <router-link :to="`/tasks/${task.id}/edit`" class="btn btn-primary">编辑</router-link>
              <button class="btn btn-danger" @click="handleDelete" :disabled="deleting">
                {{ deleting ? '删除中...' : '删除' }}
              </button>
            </div>
          </div>

          <div class="task-meta">
            <div class="meta-item">
              <span class="meta-label">状态:</span>
              <span :class="['status-badge', task.status]">{{ getStatusText(task.status) }}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">优先级:</span>
              <span :class="['priority-badge', task.priority]">{{ getPriorityText(task.priority) }}</span>
            </div>
            <div class="meta-item" v-if="task.deadline">
              <span class="meta-label">截止时间:</span>
              <span>{{ formatDate(task.deadline) }}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">创建时间:</span>
              <span>{{ formatDate(task.created_at) }}</span>
            </div>
            <div class="meta-item">
              <span class="meta-label">更新时间:</span>
              <span>{{ formatDate(task.updated_at) }}</span>
            </div>
          </div>

          <div class="task-description" v-if="task.description">
            <h3>描述</h3>
            <p>{{ task.description }}</p>
          </div>

          <router-link to="/tasks" class="back-link">← 返回任务列表</router-link>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Header from '../components/Header.vue'
import api from '../utils/api'

const route = useRoute()
const router = useRouter()

const task = ref(null)
const loading = ref(false)
const deleting = ref(false)

const fetchTask = async () => {
  loading.value = true
  try {
    const response = await api.get(`/tasks/${route.params.id}`)
    task.value = response.data
  } catch (err) {
    console.error('获取任务失败:', err)
    if (err.response?.status === 404) {
      router.push('/tasks')
    }
  } finally {
    loading.value = false
  }
}

const handleDelete = async () => {
  if (!confirm('确定要删除这个任务吗？')) return
  
  deleting.value = true
  try {
    await api.delete(`/tasks/${route.params.id}`)
    router.push('/tasks')
  } catch (err) {
    console.error('删除任务失败:', err)
    alert('删除失败，请重试')
  } finally {
    deleting.value = false
  }
}

const getStatusText = (status) => {
  const statusMap = {
    pending: '待处理',
    in_progress: '进行中',
    completed: '已完成',
    cancelled: '已取消'
  }
  return statusMap[status] || status
}

const getPriorityText = (priority) => {
  const priorityMap = {
    low: '低',
    medium: '中',
    high: '高',
    urgent: '紧急'
  }
  return priorityMap[priority] || priority
}

const formatDate = (dateStr) => {
  const date = new Date(dateStr)
  return date.toLocaleDateString('zh-CN', {
    year: 'numeric',
    month: '2-digit',
    day: '2-digit',
    hour: '2-digit',
    minute: '2-digit'
  })
}

onMounted(() => {
  fetchTask()
})
</script>

<style scoped>
.main-content {
  padding: 24px 0;
  min-height: calc(100vh - 64px);
}

.loading {
  text-align: center;
  padding: 40px;
  color: white;
  font-size: 16px;
}

.task-detail {
  max-width: 800px;
  margin: 0 auto;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding-bottom: 16px;
  border-bottom: 1px solid #e5e7eb;
}

.task-header h1 {
  color: #1f2937;
  font-size: 24px;
  margin: 0;
}

.task-actions {
  display: flex;
  gap: 12px;
}

.task-meta {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.meta-item {
  display: flex;
  align-items: center;
  gap: 8px;
}

.meta-label {
  color: #6b7280;
  font-weight: 500;
}

.status-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.status-badge.pending {
  background: #fef3c7;
  color: #d97706;
}

.status-badge.in_progress {
  background: #dbeafe;
  color: #2563eb;
}

.status-badge.completed {
  background: #d1fae5;
  color: #059669;
}

.status-badge.cancelled {
  background: #f3f4f6;
  color: #6b7280;
}

.priority-badge {
  padding: 4px 12px;
  border-radius: 20px;
  font-size: 12px;
  font-weight: 500;
}

.priority-badge.low {
  background: #ecfdf5;
  color: #059669;
}

.priority-badge.medium {
  background: #fef3c7;
  color: #d97706;
}

.priority-badge.high {
  background: #fee2e2;
  color: #dc2626;
}

.priority-badge.urgent {
  background: #fef2f2;
  color: #b91c1c;
}

.task-description h3 {
  color: #374151;
  font-size: 16px;
  margin-bottom: 8px;
}

.task-description p {
  color: #4b5563;
  line-height: 1.6;
  white-space: pre-wrap;
}

.back-link {
  display: inline-block;
  margin-top: 24px;
  color: #667eea;
  text-decoration: none;
  font-weight: 500;
}

.back-link:hover {
  text-decoration: underline;
}

@media (max-width: 768px) {
  .task-header {
    flex-direction: column;
    gap: 16px;
    align-items: stretch;
  }

  .task-actions {
    justify-content: center;
  }

  .task-meta {
    grid-template-columns: 1fr;
  }
}
</style>
