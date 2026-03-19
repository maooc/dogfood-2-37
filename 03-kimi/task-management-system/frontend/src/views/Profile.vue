<template>
  <div class="profile-page">
    <h1 class="page-title">个人中心</h1>
    
    <el-row :gutter="24">
      <!-- 左侧：用户信息卡片 -->
      <el-col :xs="24" :sm="24" :md="8" :lg="8">
        <el-card class="profile-card" shadow="never">
          <div class="profile-header">
            <el-avatar :size="100" :icon="UserFilled" class="profile-avatar" />
            <h2 class="profile-name">{{ authStore.user?.full_name || authStore.user?.username }}</h2>
            <p class="profile-username">@{{ authStore.user?.username }}</p>
          </div>
          
          <el-divider />
          
          <div class="profile-info">
            <div class="info-item">
              <el-icon><Message /></el-icon>
              <span>{{ authStore.user?.email }}</span>
            </div>
            <div class="info-item">
              <el-icon><Calendar /></el-icon>
              <span>注册于 {{ formatDate(authStore.user?.created_at) }}</span>
            </div>
          </div>
        </el-card>
        
        <!-- 统计卡片 -->
        <el-card class="stats-card" shadow="never">
          <template #header>
            <div class="card-header">
              <span>任务统计</span>
            </div>
          </template>
          <div class="stats-grid">
            <div class="stats-item">
              <div class="stats-value">{{ statistics?.total || 0 }}</div>
              <div class="stats-label">全部</div>
            </div>
            <div class="stats-item">
              <div class="stats-value">{{ statistics?.todo || 0 }}</div>
              <div class="stats-label">待办</div>
            </div>
            <div class="stats-item">
              <div class="stats-value">{{ statistics?.in_progress || 0 }}</div>
              <div class="stats-label">进行中</div>
            </div>
            <div class="stats-item">
              <div class="stats-value">{{ statistics?.completed || 0 }}</div>
              <div class="stats-label">已完成</div>
            </div>
          </div>
        </el-card>
      </el-col>
      
      <!-- 右侧：编辑表单 -->
      <el-col :xs="24" :sm="24" :md="16" :lg="16">
        <el-card class="edit-card" shadow="never">
          <template #header>
            <div class="card-header">
              <span>编辑资料</span>
            </div>
          </template>
          
          <el-form
            ref="formRef"
            :model="form"
            :rules="rules"
            label-width="100px"
            class="profile-form"
          >
            <el-form-item label="用户名">
              <el-input v-model="form.username" disabled />
              <div class="form-tip">用户名不可修改</div>
            </el-form-item>
            
            <el-form-item label="邮箱" prop="email">
              <el-input v-model="form.email" placeholder="请输入邮箱" />
            </el-form-item>
            
            <el-form-item label="姓名" prop="full_name">
              <el-input v-model="form.full_name" placeholder="请输入姓名" />
            </el-form-item>
            
            <el-divider content-position="left">修改密码（可选）</el-divider>
            
            <el-form-item label="新密码" prop="password">
              <el-input
                v-model="form.password"
                type="password"
                placeholder="不修改请留空"
                show-password
              />
            </el-form-item>
            
            <el-form-item label="确认密码" prop="confirmPassword">
              <el-input
                v-model="form.confirmPassword"
                type="password"
                placeholder="请再次输入新密码"
                show-password
              />
            </el-form-item>
            
            <el-form-item>
              <el-button
                type="primary"
                @click="handleSubmit"
                :loading="submitting"
              >
                保存修改
              </el-button>
              <el-button @click="resetForm">重置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
        
        <!-- 危险操作 -->
        <el-card class="danger-card" shadow="never">
          <template #header>
            <div class="card-header danger">
              <span>危险操作</span>
            </div>
          </template>
          <div class="danger-content">
            <div class="danger-item">
              <div>
                <h4>退出登录</h4>
                <p>退出当前账号，需要重新登录</p>
              </div>
              <el-button @click="handleLogout">退出登录</el-button>
            </div>
            <el-divider />
            <div class="danger-item">
              <div>
                <h4>删除账号</h4>
                <p>删除账号后，所有数据将被永久删除，无法恢复</p>
              </div>
              <el-button type="danger" @click="handleDeleteAccount">删除账号</el-button>
            </div>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { UserFilled, Message, Calendar } from '@element-plus/icons-vue'
import { useAuthStore } from '@/stores/auth'
import { useTaskStore } from '@/stores/task'
import { updateUser, deleteUser } from '@/api/auth'
import dayjs from 'dayjs'

const router = useRouter()
const authStore = useAuthStore()
const taskStore = useTaskStore()
const formRef = ref(null)

const submitting = ref(false)
const statistics = computed(() => taskStore.statistics)

const form = reactive({
  username: '',
  email: '',
  full_name: '',
  password: '',
  confirmPassword: ''
})

const validateConfirmPassword = (rule, value, callback) => {
  if (form.password && value !== form.password) {
    callback(new Error('两次输入的密码不一致'))
  } else {
    callback()
  }
}

const rules = {
  email: [
    { required: true, message: '请输入邮箱', trigger: 'blur' },
    { type: 'email', message: '请输入正确的邮箱格式', trigger: 'blur' }
  ],
  full_name: [
    { max: 100, message: '姓名最多100个字符', trigger: 'blur' }
  ],
  password: [
    { min: 6, message: '密码至少6个字符', trigger: 'blur' }
  ],
  confirmPassword: [
    { validator: validateConfirmPassword, trigger: 'blur' }
  ]
}

// 格式化日期
const formatDate = (date) => {
  if (!date) return '-'
  return dayjs(date).format('YYYY年MM月DD日')
}

// 初始化表单
const initForm = () => {
  const user = authStore.user
  if (user) {
    form.username = user.username
    form.email = user.email
    form.full_name = user.full_name || ''
    form.password = ''
    form.confirmPassword = ''
  }
}

// 提交表单
const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitting.value = true
      try {
        const updateData = {
          email: form.email,
          full_name: form.full_name
        }
        
        if (form.password) {
          updateData.password = form.password
        }
        
        const response = await updateUser(updateData)
        authStore.updateUser(response)
        ElMessage.success('资料更新成功')
        
        // 清空密码字段
        form.password = ''
        form.confirmPassword = ''
      } catch (error) {
        ElMessage.error(error.response?.data?.detail || '更新失败')
      } finally {
        submitting.value = false
      }
    }
  })
}

// 重置表单
const resetForm = () => {
  initForm()
}

// 退出登录
const handleLogout = () => {
  ElMessageBox.confirm(
    '确定要退出登录吗？',
    '提示',
    {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(() => {
    authStore.logout()
    ElMessage.success('已退出登录')
    router.push('/login')
  }).catch(() => {})
}

// 删除账号
const handleDeleteAccount = () => {
  ElMessageBox.confirm(
    '确定要删除账号吗？此操作不可恢复，所有数据将被永久删除！',
    '警告',
    {
      confirmButtonText: '确定删除',
      cancelButtonText: '取消',
      type: 'error'
    }
  ).then(async () => {
    try {
      await deleteUser()
      authStore.logout()
      ElMessage.success('账号已删除')
      router.push('/login')
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

onMounted(() => {
  initForm()
  taskStore.fetchStatistics()
})
</script>

<style scoped>
.profile-page {
  max-width: 1200px;
  margin: 0 auto;
}

.page-title {
  font-size: 24px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 24px;
}

.profile-card {
  margin-bottom: 20px;
}

.profile-header {
  text-align: center;
  padding: 20px 0;
}

.profile-avatar {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  font-size: 40px;
}

.profile-name {
  font-size: 20px;
  font-weight: 600;
  color: #303133;
  margin: 16px 0 4px;
}

.profile-username {
  font-size: 14px;
  color: #909399;
  margin: 0;
}

.profile-info {
  padding: 0 10px;
}

.info-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 0;
  color: #606266;
  font-size: 14px;
}

.info-item .el-icon {
  color: #909399;
  font-size: 16px;
}

.stats-card {
  margin-bottom: 20px;
}

.card-header {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
}

.card-header.danger {
  color: #f56c6c;
}

.stats-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 16px;
}

.stats-item {
  text-align: center;
  padding: 16px;
  background: #f5f7fa;
  border-radius: 8px;
}

.stats-value {
  font-size: 24px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 4px;
}

.stats-label {
  font-size: 12px;
  color: #909399;
}

.edit-card {
  margin-bottom: 20px;
}

.profile-form {
  max-width: 500px;
}

.form-tip {
  font-size: 12px;
  color: #909399;
  margin-top: 4px;
}

.danger-card {
  border: 1px solid #fde2e2;
}

.danger-content {
  padding: 10px 0;
}

.danger-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 10px 0;
}

.danger-item h4 {
  font-size: 14px;
  font-weight: 500;
  color: #606266;
  margin: 0 0 4px;
}

.danger-item p {
  font-size: 12px;
  color: #909399;
  margin: 0;
}

@media (max-width: 768px) {
  .danger-item {
    flex-direction: column;
    align-items: flex-start;
    gap: 12px;
  }
  
  .danger-item .el-button {
    width: 100%;
  }
}
</style>
