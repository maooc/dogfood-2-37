<template>
  <div>
    <Header />
    <main class="main-content">
      <div class="container">
        <div class="card profile-card">
          <h1>个人中心</h1>
          
          <div class="profile-info">
            <div class="avatar-section">
              <div class="avatar">
                {{ user?.username?.charAt(0)?.toUpperCase() || 'U' }}
              </div>
              <div class="user-basic">
                <h2>{{ user?.username }}</h2>
                <p>{{ user?.email }}</p>
              </div>
            </div>
          </div>

          <form @submit.prevent="handleUpdate">
            <div class="form-group">
              <label>用户名</label>
              <input
                v-model="form.username"
                type="text"
                placeholder="请输入用户名"
              />
            </div>

            <div class="form-group">
              <label>邮箱</label>
              <input
                v-model="form.email"
                type="email"
                placeholder="请输入邮箱"
              />
            </div>

            <div v-if="success" class="success-message">{{ success }}</div>
            <div v-if="error" class="error-message">{{ error }}</div>

            <div class="form-actions">
              <button type="submit" class="btn btn-primary" :disabled="loading">
                {{ loading ? '保存中...' : '保存更改' }}
              </button>
            </div>
          </form>

          <div class="account-info">
            <h3>账户信息</h3>
            <div class="info-item">
              <span class="label">用户ID:</span>
              <span class="value">{{ user?.id }}</span>
            </div>
            <div class="info-item">
              <span class="label">注册时间:</span>
              <span class="value">{{ formatDate(user?.created_at) }}</span>
            </div>
            <div class="info-item">
              <span class="label">最后更新:</span>
              <span class="value">{{ formatDate(user?.updated_at) }}</span>
            </div>
          </div>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useAuthStore } from '../store/auth'
import Header from '../components/Header.vue'
import api from '../utils/api'

const authStore = useAuthStore()

const user = computed(() => authStore.user)

const form = ref({
  username: '',
  email: ''
})
const loading = ref(false)
const error = ref('')
const success = ref('')

const handleUpdate = async () => {
  error.value = ''
  success.value = ''
  loading.value = true
  
  try {
    const updateData = {}
    if (form.value.username && form.value.username !== user.value?.username) {
      updateData.username = form.value.username
    }
    if (form.value.email && form.value.email !== user.value?.email) {
      updateData.email = form.value.email
    }

    if (Object.keys(updateData).length === 0) {
      success.value = '没有需要更新的内容'
      return
    }

    const response = await api.put('/users/me', updateData)
    authStore.updateUser(response.data)
    success.value = '个人信息更新成功！'
  } catch (err) {
    error.value = err.response?.data?.detail || '更新失败，请重试'
  } finally {
    loading.value = false
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return '-'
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
  if (user.value) {
    form.value.username = user.value.username
    form.value.email = user.value.email
  }
})
</script>

<style scoped>
.main-content {
  padding: 24px 0;
  min-height: calc(100vh - 64px);
}

.profile-card {
  max-width: 500px;
  margin: 0 auto;
}

.profile-card h1 {
  color: #1f2937;
  font-size: 24px;
  margin-bottom: 24px;
  text-align: center;
}

.profile-info {
  margin-bottom: 32px;
  padding-bottom: 24px;
  border-bottom: 1px solid #e5e7eb;
}

.avatar-section {
  display: flex;
  align-items: center;
  gap: 16px;
}

.avatar {
  width: 80px;
  height: 80px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 50%;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 32px;
  font-weight: 600;
  color: white;
}

.user-basic h2 {
  color: #1f2937;
  font-size: 20px;
  margin: 0 0 4px;
}

.user-basic p {
  color: #6b7280;
  margin: 0;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  margin-top: 24px;
}

.account-info {
  margin-top: 32px;
  padding-top: 24px;
  border-top: 1px solid #e5e7eb;
}

.account-info h3 {
  color: #374151;
  font-size: 16px;
  margin-bottom: 16px;
}

.info-item {
  display: flex;
  justify-content: space-between;
  padding: 12px 0;
  border-bottom: 1px solid #f3f4f6;
}

.info-item:last-child {
  border-bottom: none;
}

.info-item .label {
  color: #6b7280;
}

.info-item .value {
  color: #374151;
  font-weight: 500;
}

@media (max-width: 768px) {
  .avatar-section {
    flex-direction: column;
    text-align: center;
  }

  .info-item {
    flex-direction: column;
    gap: 4px;
  }
}
</style>
