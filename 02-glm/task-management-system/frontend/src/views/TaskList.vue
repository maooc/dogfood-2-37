<template>
  <div class="task-list-container">
    <div class="task-list-header">
      <h1>我的任务</h1>
      <button @click="showCreateModal = true" class="btn-create">
        + 新建任务
      </button>
    </div>

    <div class="filters">
      <input
        v-model="filters.keyword"
        type="text"
        placeholder="搜索任务..."
        class="search-input"
        @input="loadTasks"
      />
      <select v-model="filters.status" @change="loadTasks" class="filter-select">
        <option value="">全部状态</option>
        <option value="pending">待处理</option>
        <option value="in_progress">进行中</option>
        <option value="completed">已完成</option>
      </select>
      <select v-model="filters.priority" @change="loadTasks" class="filter-select">
        <option value="">全部优先级</option>
        <option value="low">低</option>
        <option value="medium">中</option>
        <option value="high">高</option>
      </select>
    </div>

    <div v-if="loading" class="loading">加载中...</div>
    
    <div v-else-if="tasks.length === 0" class="empty-state">
      <p>暂无任务，点击"新建任务"开始吧！</p>
    </div>

    <div v-else class="task-grid">
      <TaskCard
        v-for="task in tasks"
        :key="task.id"
        :task="task"
      />
    </div>

    <div v-if="showCreateModal" class="modal-overlay" @click="showCreateModal = false">
      <div class="modal" @click.stop>
        <h2>新建任务</h2>
        <form @submit.prevent="createTask">
          <div class="form-group">
            <label>标题 *</label>
            <input v-model="newTask.title" type="text" required />
          </div>
          <div class="form-group">
            <label>描述</label>
            <textarea v-model="newTask.description" rows="3"></textarea>
          </div>
          <div class="form-row">
            <div class="form-group">
              <label>状态</label>
              <select v-model="newTask.status">
                <option value="pending">待处理</option>
                <option value="in_progress">进行中</option>
                <option value="completed">已完成</option>
              </select>
            </div>
            <div class="form-group">
              <label>优先级</label>
              <select v-model="newTask.priority">
                <option value="low">低</option>
                <option value="medium">中</option>
                <option value="high">高</option>
              </select>
            </div>
          </div>
          <div class="form-group">
            <label>截止时间</label>
            <input v-model="newTask.due_date" type="datetime-local" />
          </div>
          <div class="modal-actions">
            <button type="button" @click="showCreateModal = false" class="btn-cancel">
              取消
            </button>
            <button type="submit" class="btn-primary">创建</button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { api } from '../api'
import TaskCard from '../components/TaskCard.vue'

const tasks = ref([])
const loading = ref(false)
const showCreateModal = ref(false)

const filters = ref({
  keyword: '',
  status: '',
  priority: ''
})

const newTask = ref({
  title: '',
  description: '',
  status: 'pending',
  priority: 'medium',
  due_date: ''
})

const loadTasks = async () => {
  loading.value = true
  try {
    const params = {}
    if (filters.value.keyword) params.keyword = filters.value.keyword
    if (filters.value.status) params.status = filters.value.status
    if (filters.value.priority) params.priority = filters.value.priority
    
    tasks.value = await api.getTasks(params)
  } catch (error) {
    console.error('加载任务失败:', error)
  } finally {
    loading.value = false
  }
}

const createTask = async () => {
  try {
    const taskData = { ...newTask.value }
    if (taskData.due_date) {
      taskData.due_date = new Date(taskData.due_date).toISOString()
    }
    
    await api.createTask(taskData)
    showCreateModal.value = false
    newTask.value = {
      title: '',
      description: '',
      status: 'pending',
      priority: 'medium',
      due_date: ''
    }
    await loadTasks()
  } catch (error) {
    console.error('创建任务失败:', error)
  }
}

onMounted(() => {
  loadTasks()
})
</script>

<style scoped>
.task-list-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 2rem;
}

.task-list-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 2rem;
}

.task-list-header h1 {
  font-size: 2rem;
  color: #333;
  margin: 0;
}

.btn-create {
  background-color: #4a90e2;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  font-size: 1rem;
  cursor: pointer;
  transition: background-color 0.3s;
}

.btn-create:hover {
  background-color: #357abd;
}

.filters {
  display: flex;
  gap: 1rem;
  margin-bottom: 2rem;
  flex-wrap: wrap;
}

.search-input {
  flex: 1;
  min-width: 200px;
  padding: 0.75rem 1rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
}

.filter-select {
  padding: 0.75rem 1rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
  background-color: #fff;
  cursor: pointer;
}

.loading {
  text-align: center;
  padding: 3rem;
  color: #666;
}

.empty-state {
  text-align: center;
  padding: 3rem;
  color: #999;
}

.task-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(300px, 1fr));
  gap: 1.5rem;
}

.modal-overlay {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background-color: rgba(0, 0, 0, 0.5);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 1rem;
}

.modal {
  background-color: #fff;
  border-radius: 12px;
  padding: 2rem;
  width: 100%;
  max-width: 500px;
  max-height: 90vh;
  overflow-y: auto;
}

.modal h2 {
  margin: 0 0 1.5rem 0;
  color: #333;
}

.form-group {
  margin-bottom: 1rem;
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

.modal-actions {
  display: flex;
  gap: 1rem;
  margin-top: 1.5rem;
}

.btn-cancel {
  flex: 1;
  padding: 0.75rem;
  border: 1px solid #ddd;
  background-color: #fff;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1rem;
}

.btn-primary {
  flex: 1;
  padding: 0.75rem;
  background-color: #4a90e2;
  color: white;
  border: none;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1rem;
}

@media (max-width: 768px) {
  .task-list-container {
    padding: 1rem;
  }
  
  .task-list-header {
    flex-direction: column;
    gap: 1rem;
    align-items: stretch;
  }
  
  .filters {
    flex-direction: column;
  }
  
  .form-row {
    grid-template-columns: 1fr;
  }
}
</style>
