<template>
  <div>
    <Header />
    <main class="main-content">
      <div class="container">
        <div class="page-header">
          <h1>我的任务</h1>
          <router-link to="/tasks/create" class="btn btn-primary">
            + 创建任务
          </router-link>
        </div>

        <div class="filters card">
          <div class="filter-group">
            <label>状态筛选</label>
            <select v-model="filters.status" @change="fetchTasks">
              <option value="">全部状态</option>
              <option value="pending">待处理</option>
              <option value="in_progress">进行中</option>
              <option value="completed">已完成</option>
              <option value="cancelled">已取消</option>
            </select>
          </div>
          <div class="filter-group">
            <label>优先级筛选</label>
            <select v-model="filters.priority" @change="fetchTasks">
              <option value="">全部优先级</option>
              <option value="low">低</option>
              <option value="medium">中</option>
              <option value="high">高</option>
              <option value="urgent">紧急</option>
            </select>
          </div>
          <div class="filter-group">
            <label>搜索</label>
            <input
              v-model="filters.keyword"
              type="text"
              placeholder="搜索任务..."
              @input="fetchTasks"
            />
          </div>
        </div>

        <div v-if="loading" class="loading">加载中...</div>
        
        <div v-else-if="tasks.length === 0" class="empty-state card">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M9 11l3 3L22 4" />
            <path d="M21 12v7a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11" />
          </svg>
          <p>暂无任务，点击上方按钮创建第一个任务</p>
        </div>

        <div v-else class="task-list">
          <div
            v-for="task in tasks"
            :key="task.id"
            class="task-card card"
            @click="goToDetail(task.id)"
          >
            <div class="task-header">
              <h3 class="task-title">{{ task.title }}</h3>
              <span :class="['status-badge', task.status]">{{ getStatusText(task.status) }}</span>
            </div>
            <p class="task-description" v-if="task.description">{{ task.description }}</p>
            <div class="task-footer">
              <span :class="['priority-badge', task.priority]">{{ getPriorityText(task.priority) }}</span>
              <span class="deadline" v-if="task.deadline">
                截止: {{ formatDate(task.deadline) }}
              </span>
              <span class="created-at">创建: {{ formatDate(task.created_at) }}</span>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import Header from '../components/Header.vue'
import api from '../utils/api'

const router = useRouter()

const tasks = ref([])
const loading = ref(false)
const filters = ref({
  status: '',
  priority: '',
  keyword: ''
})

const fetchTasks = async () => {
  loading.value = true
  try {
    const params = {}
    if (filters.value.status) params.status = filters.value.status
    if (filters.value.priority) params.priority = filters.value.priority
    if (filters.value.keyword) params.keyword = filters.value.keyword

    const response = await api.get('/tasks', { params })
    tasks.value = response.data
  } catch (err) {
    console.error('获取任务失败:', err)
  } finally {
    loading.value = false
  }
}

const goToDetail = (id) => {
  router.push(`/tasks/${id}`)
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
  fetchTasks()
})
</script>

<style scoped>
.main-content {
  padding: 24px 0;
  min-height: calc(100vh - 64px);
}

.page-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.page-header h1 {
  color: white;
  font-size: 28px;
}

.filters {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
  gap: 16px;
  margin-bottom: 24px;
}

.filter-group label {
  display: block;
  margin-bottom: 8px;
  font-weight: 500;
  color: #374151;
}

.filter-group select,
.filter-group input {
  width: 100%;
  padding: 10px;
  border: 2px solid #e5e7eb;
  border-radius: 6px;
  font-size: 14px;
}

.loading {
  text-align: center;
  padding: 40px;
  color: white;
  font-size: 16px;
}

.empty-state {
  text-align: center;
  padding: 48px;
  color: #6b7280;
}

.empty-state svg {
  width: 64px;
  height: 64px;
  margin: 0 auto 16px;
  opacity: 0.5;
}

.task-list {
  display: grid;
  gap: 16px;
}

.task-card {
  cursor: pointer;
  transition: transform 0.2s ease, box-shadow 0.2s ease;
}

.task-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.15);
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 12px;
}

.task-title {
  font-size: 18px;
  color: #1f2937;
  margin: 0;
  flex: 1;
  margin-right: 16px;
}

.task-description {
  color: #6b7280;
  margin-bottom: 16px;
  line-height: 1.5;
}

.task-footer {
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
  align-items: center;
  font-size: 13px;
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

.deadline,
.created-at {
  color: #9ca3af;
}

@media (max-width: 768px) {
  .page-header {
    flex-direction: column;
    gap: 16px;
    align-items: stretch;
  }

  .page-header h1 {
    font-size: 24px;
    text-align: center;
  }

  .task-footer {
    flex-direction: column;
    align-items: flex-start;
  }
}
</style>
