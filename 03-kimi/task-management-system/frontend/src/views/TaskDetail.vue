<template>
  <div class="task-detail-page">
    <el-page-header @back="goBack" title="任务详情" />
    
    <el-card class="detail-card" v-loading="loading" shadow="never">
      <template v-if="task">
        <div class="task-header">
          <h1 class="task-title">{{ task.title }}</h1>
          <div class="task-actions">
            <el-button @click="handleEdit">
              <el-icon><Edit /></el-icon>编辑
            </el-button>
            <el-button type="danger" @click="handleDelete">
              <el-icon><Delete /></el-icon>删除
            </el-button>
          </div>
        </div>
        
        <div class="task-meta">
          <div class="meta-item">
            <span class="meta-label">状态：</span>
            <el-tag :type="getStatusType(task.status)" size="large">
              {{ getStatusLabel(task.status) }}
            </el-tag>
          </div>
          <div class="meta-item">
            <span class="meta-label">优先级：</span>
            <el-tag :type="getPriorityType(task.priority)" size="large">
              {{ getPriorityLabel(task.priority) }}
            </el-tag>
          </div>
          <div class="meta-item" v-if="task.due_date">
            <span class="meta-label">截止时间：</span>
            <span class="meta-value">{{ formatDate(task.due_date) }}</span>
          </div>
          <div class="meta-item">
            <span class="meta-label">创建时间：</span>
            <span class="meta-value">{{ formatDate(task.created_at) }}</span>
          </div>
          <div class="meta-item">
            <span class="meta-label">更新时间：</span>
            <span class="meta-value">{{ formatDate(task.updated_at) }}</span>
          </div>
        </div>
        
        <el-divider />
        
        <div class="task-content">
          <h3>任务描述</h3>
          <div class="description" v-if="task.description">
            {{ task.description }}
          </div>
          <el-empty v-else description="暂无描述" />
        </div>
        
        <el-divider />
        
        <div class="task-status-actions">
          <h3>快速操作</h3>
          <div class="status-buttons">
            <el-button
              :type="task.status === 'todo' ? 'primary' : 'default'"
              @click="updateStatus('todo')"
              :disabled="task.status === 'todo'"
            >
              标记为待办
            </el-button>
            <el-button
              :type="task.status === 'in_progress' ? 'warning' : 'default'"
              @click="updateStatus('in_progress')"
              :disabled="task.status === 'in_progress'"
            >
              标记为进行中
            </el-button>
            <el-button
              :type="task.status === 'completed' ? 'success' : 'default'"
              @click="updateStatus('completed')"
              :disabled="task.status === 'completed'"
            >
              标记为已完成
            </el-button>
          </div>
        </div>
      </template>
      
      <el-empty v-else description="任务不存在或已被删除" />
    </el-card>
    
    <!-- 编辑对话框 -->
    <el-dialog
      v-model="dialogVisible"
      title="编辑任务"
      width="600px"
      destroy-on-close
    >
      <el-form
        ref="formRef"
        :model="form"
        :rules="rules"
        label-width="80px"
      >
        <el-form-item label="标题" prop="title">
          <el-input v-model="form.title" placeholder="请输入任务标题" />
        </el-form-item>
        
        <el-form-item label="描述">
          <el-input
            v-model="form.description"
            type="textarea"
            :rows="4"
            placeholder="请输入任务描述"
          />
        </el-form-item>
        
        <el-form-item label="状态">
          <el-select v-model="form.status" style="width: 100%">
            <el-option label="待办" value="todo" />
            <el-option label="进行中" value="in_progress" />
            <el-option label="已完成" value="completed" />
          </el-select>
        </el-form-item>
        
        <el-form-item label="优先级">
          <el-select v-model="form.priority" style="width: 100%">
            <el-option label="高" value="high" />
            <el-option label="中" value="medium" />
            <el-option label="低" value="low" />
          </el-select>
        </el-form-item>
        
        <el-form-item label="截止时间">
          <el-date-picker
            v-model="form.due_date"
            type="datetime"
            placeholder="选择截止时间"
            style="width: 100%"
            value-format="YYYY-MM-DDTHH:mm:ss"
          />
        </el-form-item>
      </el-form>
      
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSubmit" :loading="submitting">
          保存
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { Edit, Delete } from '@element-plus/icons-vue'
import { useTaskStore } from '@/stores/task'
import dayjs from 'dayjs'

const route = useRoute()
const router = useRouter()
const taskStore = useTaskStore()
const formRef = ref(null)

const task = ref(null)
const loading = ref(false)
const dialogVisible = ref(false)
const submitting = ref(false)

const form = reactive({
  title: '',
  description: '',
  status: 'todo',
  priority: 'medium',
  due_date: null
})

const rules = {
  title: [
    { required: true, message: '请输入任务标题', trigger: 'blur' },
    { max: 200, message: '标题最多200个字符', trigger: 'blur' }
  ]
}

// 状态映射
const getStatusType = (status) => {
  const map = {
    todo: 'info',
    in_progress: 'warning',
    completed: 'success'
  }
  return map[status] || 'info'
}

const getStatusLabel = (status) => {
  const map = {
    todo: '待办',
    in_progress: '进行中',
    completed: '已完成'
  }
  return map[status] || status
}

// 优先级映射
const getPriorityType = (priority) => {
  const map = {
    low: 'info',
    medium: 'warning',
    high: 'danger'
  }
  return map[priority] || 'info'
}

const getPriorityLabel = (priority) => {
  const map = {
    low: '低',
    medium: '中',
    high: '高'
  }
  return map[priority] || priority
}

// 格式化日期
const formatDate = (date) => {
  if (!date) return '-'
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

// 加载任务详情
const loadTask = async () => {
  loading.value = true
  try {
    const id = parseInt(route.params.id)
    task.value = await taskStore.fetchTask(id)
  } catch (error) {
    ElMessage.error('加载任务失败')
  } finally {
    loading.value = false
  }
}

// 返回
const goBack = () => {
  router.push('/tasks')
}

// 编辑
const handleEdit = () => {
  form.title = task.value.title
  form.description = task.value.description || ''
  form.status = task.value.status
  form.priority = task.value.priority
  form.due_date = task.value.due_date
  dialogVisible.value = true
}

// 提交编辑
const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitting.value = true
      try {
        await taskStore.updateTask(task.value.id, form)
        ElMessage.success('任务更新成功')
        dialogVisible.value = false
        await loadTask()
      } catch (error) {
        ElMessage.error('更新失败')
      } finally {
        submitting.value = false
      }
    }
  })
}

// 删除
const handleDelete = () => {
  ElMessageBox.confirm(
    `确定要删除任务"${task.value.title}"吗？`,
    '确认删除',
    {
      confirmButtonText: '删除',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(async () => {
    try {
      await taskStore.deleteTask(task.value.id)
      ElMessage.success('删除成功')
      router.push('/tasks')
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

// 更新状态
const updateStatus = async (status) => {
  try {
    await taskStore.updateTask(task.value.id, { status })
    ElMessage.success('状态更新成功')
    await loadTask()
  } catch (error) {
    ElMessage.error('更新失败')
  }
}

onMounted(() => {
  loadTask()
})
</script>

<style scoped>
.task-detail-page {
  max-width: 1000px;
  margin: 0 auto;
}

.detail-card {
  margin-top: 20px;
}

.task-header {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  margin-bottom: 24px;
  flex-wrap: wrap;
  gap: 16px;
}

.task-title {
  font-size: 24px;
  font-weight: 600;
  color: #303133;
  margin: 0;
  flex: 1;
}

.task-actions {
  display: flex;
  gap: 12px;
}

.task-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 24px;
  margin-bottom: 24px;
}

.meta-item {
  display: flex;
  align-items: center;
}

.meta-label {
  color: #909399;
  font-size: 14px;
}

.meta-value {
  color: #606266;
  font-size: 14px;
}

.task-content h3,
.task-status-actions h3 {
  font-size: 16px;
  font-weight: 600;
  color: #303133;
  margin-bottom: 16px;
}

.description {
  font-size: 14px;
  line-height: 1.8;
  color: #606266;
  white-space: pre-wrap;
}

.status-buttons {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

@media (max-width: 768px) {
  .task-header {
    flex-direction: column;
  }
  
  .task-actions {
    width: 100%;
  }
  
  .task-meta {
    flex-direction: column;
    gap: 12px;
  }
  
  .status-buttons {
    flex-direction: column;
  }
  
  .status-buttons .el-button {
    width: 100%;
  }
}
</style>
