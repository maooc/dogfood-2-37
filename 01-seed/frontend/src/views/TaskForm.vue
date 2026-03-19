<template>
  <div>
    <Header />
    <main class="main-content">
      <div class="container">
        <div class="card task-form">
          <h1>{{ isEdit ? '编辑任务' : '创建任务' }}</h1>
          
          <form @submit.prevent="handleSubmit">
            <div class="form-group">
              <label>标题 *</label>
              <input
                v-model="form.title"
                type="text"
                placeholder="请输入任务标题"
                required
              />
            </div>

            <div class="form-group">
              <label>描述</label>
              <textarea
                v-model="form.description"
                placeholder="请输入任务描述"
                rows="4"
              ></textarea>
            </div>

            <div class="form-row">
              <div class="form-group">
                <label>状态</label>
                <select v-model="form.status">
                  <option value="pending">待处理</option>
                  <option value="in_progress">进行中</option>
                  <option value="completed">已完成</option>
                  <option value="cancelled">已取消</option>
                </select>
              </div>

              <div class="form-group">
                <label>优先级</label>
                <select v-model="form.priority">
                  <option value="low">低</option>
                  <option value="medium">中</option>
                  <option value="high">高</option>
                  <option value="urgent">紧急</option>
                </select>
              </div>
            </div>

            <div class="form-group">
              <label>截止时间</label>
              <input
                v-model="form.deadline"
                type="datetime-local"
              />
            </div>

            <div v-if="error" class="error-message">{{ error }}</div>

            <div class="form-actions">
              <router-link to="/tasks" class="btn btn-secondary">取消</router-link>
              <button type="submit" class="btn btn-primary" :disabled="loading">
                {{ loading ? '保存中...' : '保存' }}
              </button>
            </div>
          </form>
        </div>
      </div>
    </main>
  </div>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import Header from '../components/Header.vue'
import api from '../utils/api'

const route = useRoute()
const router = useRouter()

const isEdit = computed(() => !!route.params.id)

const form = ref({
  title: '',
  description: '',
  status: 'pending',
  priority: 'medium',
  deadline: ''
})
const loading = ref(false)
const error = ref('')

const fetchTask = async () => {
  if (!isEdit.value) return
  
  try {
    const response = await api.get(`/tasks/${route.params.id}`)
    const task = response.data
    form.value = {
      title: task.title,
      description: task.description || '',
      status: task.status,
      priority: task.priority,
      deadline: task.deadline ? task.deadline.slice(0, 16) : ''
    }
  } catch (err) {
    console.error('获取任务失败:', err)
    if (err.response?.status === 404) {
      router.push('/tasks')
    }
  }
}

const handleSubmit = async () => {
  error.value = ''
  loading.value = true
  
  try {
    const data = { ...form.value }
    if (!data.deadline) {
      delete data.deadline
    }

    if (isEdit.value) {
      await api.put(`/tasks/${route.params.id}`, data)
    } else {
      await api.post('/tasks', data)
    }
    
    router.push('/tasks')
  } catch (err) {
    error.value = err.response?.data?.detail || '保存失败，请重试'
  } finally {
    loading.value = false
  }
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

.task-form {
  max-width: 600px;
  margin: 0 auto;
}

.task-form h1 {
  color: #1f2937;
  font-size: 24px;
  margin-bottom: 24px;
  text-align: center;
}

.form-row {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

.form-actions {
  display: flex;
  justify-content: flex-end;
  gap: 12px;
  margin-top: 24px;
}

@media (max-width: 768px) {
  .form-row {
    grid-template-columns: 1fr;
  }

  .form-actions {
    flex-direction: column-reverse;
  }

  .form-actions .btn {
    width: 100%;
  }
}
</style>
