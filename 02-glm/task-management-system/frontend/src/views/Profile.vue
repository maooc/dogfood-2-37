<template>
  <div class="profile-container">
    <div class="profile-card">
      <h1>个人中心</h1>
      
      <div v-if="!isEditing" class="profile-info">
        <div class="info-item">
          <label>用户名</label>
          <p>{{ user?.username }}</p>
        </div>
        <div class="info-item">
          <label>邮箱</label>
          <p>{{ user?.email }}</p>
        </div>
        <div class="info-item">
          <label>注册时间</label>
          <p>{{ formatDate(user?.created_at) }}</p>
        </div>
        <div class="info-item">
          <label>最后更新</label>
          <p>{{ formatDate(user?.updated_at) }}</p>
        </div>
        
        <button @click="toggleEdit" class="btn-edit">编辑信息</button>
      </div>

      <div v-else class="edit-form">
        <form @submit.prevent="updateProfile">
          <div class="form-group">
            <label>用户名</label>
            <input v-model="editForm.username" type="text" required minlength="3" />
          </div>
          <div class="form-group">
            <label>邮箱</label>
            <input v-model="editForm.email" type="email" required />
          </div>
          
          <div v-if="errorMessage" class="error-message">
            {{ errorMessage }}
          </div>
          <div v-if="successMessage" class="success-message">
            {{ successMessage }}
          </div>
          
          <div class="form-actions">
            <button type="button" @click="toggleEdit" class="btn-cancel">
              取消
            </button>
            <button type="submit" class="btn-primary" :disabled="loading">
              {{ loading ? '保存中...' : '保存' }}
            </button>
          </div>
        </form>
      </div>
    </div>

    <div class="stats-card">
      <h2>任务统计</h2>
      <div class="stats-grid">
        <div class="stat-item">
          <span class="stat-number">{{ stats.total }}</span>
          <span class="stat-label">总任务数</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">{{ stats.pending }}</span>
          <span class="stat-label">待处理</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">{{ stats.inProgress }}</span>
          <span class="stat-label">进行中</span>
        </div>
        <div class="stat-item">
          <span class="stat-number">{{ stats.completed }}</span>
          <span class="stat-label">已完成</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useAuthStore } from '../store'
import { api } from '../api'

const authStore = useAuthStore()

const user = computed(() => authStore.user)
const isEditing = ref(false)
const loading = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

const editForm = ref({
  username: '',
  email: ''
})

const stats = ref({
  total: 0,
  pending: 0,
  inProgress: 0,
  completed: 0
})

const formatDate = (dateString) => {
  if (!dateString) return ''
  const date = new Date(dateString)
  return date.toLocaleString('zh-CN')
}

const toggleEdit = () => {
  if (isEditing.value) {
    isEditing.value = false
    errorMessage.value = ''
    successMessage.value = ''
  } else {
    editForm.value = {
      username: user.value?.username || '',
      email: user.value?.email || ''
    }
    isEditing.value = true
  }
}

const updateProfile = async () => {
  loading.value = true
  errorMessage.value = ''
  successMessage.value = ''
  
  const result = await authStore.updateUserInfo(editForm.value)
  
  if (result.success) {
    successMessage.value = '信息更新成功！'
    setTimeout(() => {
      isEditing.value = false
      successMessage.value = ''
    }, 1500)
  } else {
    errorMessage.value = result.message
  }
  
  loading.value = false
}

const loadStats = async () => {
  try {
    const tasks = await api.getTasks()
    stats.value = {
      total: tasks.length,
      pending: tasks.filter(t => t.status === 'pending').length,
      inProgress: tasks.filter(t => t.status === 'in_progress').length,
      completed: tasks.filter(t => t.status === 'completed').length
    }
  } catch (error) {
    console.error('加载统计失败:', error)
  }
}

onMounted(() => {
  loadStats()
})
</script>

<style scoped>
.profile-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 2rem;
}

.profile-card,
.stats-card {
  background-color: #fff;
  border-radius: 12px;
  padding: 2rem;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
  margin-bottom: 2rem;
}

.profile-card h1,
.stats-card h2 {
  margin: 0 0 1.5rem 0;
  color: #333;
}

.profile-info {
  display: flex;
  flex-direction: column;
  gap: 1.5rem;
}

.info-item {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.info-item label {
  color: #888;
  font-size: 0.9rem;
}

.info-item p {
  margin: 0;
  font-size: 1.1rem;
  color: #333;
}

.btn-edit {
  background-color: #4a90e2;
  color: white;
  border: none;
  padding: 0.75rem 1.5rem;
  border-radius: 6px;
  cursor: pointer;
  font-size: 1rem;
  align-self: flex-start;
}

.edit-form {
  display: flex;
  flex-direction: column;
  gap: 1.25rem;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 0.5rem;
}

.form-group label {
  color: #555;
  font-weight: 500;
}

.form-group input {
  padding: 0.75rem;
  border: 1px solid #ddd;
  border-radius: 6px;
  font-size: 1rem;
}

.error-message {
  color: #e74c3c;
  font-size: 0.9rem;
}

.success-message {
  color: #2e7d32;
  font-size: 0.9rem;
}

.form-actions {
  display: flex;
  gap: 1rem;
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

.btn-primary:disabled {
  background-color: #ccc;
  cursor: not-allowed;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
  gap: 1.5rem;
}

.stat-item {
  text-align: center;
  padding: 1.5rem;
  background-color: #f8f9fa;
  border-radius: 8px;
}

.stat-number {
  display: block;
  font-size: 2.5rem;
  font-weight: bold;
  color: #4a90e2;
  margin-bottom: 0.5rem;
}

.stat-label {
  color: #666;
  font-size: 0.9rem;
}

@media (max-width: 768px) {
  .profile-container {
    padding: 1rem;
  }
  
  .stats-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}
</style>
