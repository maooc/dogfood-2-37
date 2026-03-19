<template>
  <div class="tasks-page">
    <!-- 统计卡片 -->
    <div class="statistics-row">
      <el-row :gutter="16">
        <el-col :xs="12" :sm="12" :md="6" :lg="6">
          <div class="stat-card total">
            <div class="stat-icon"><el-icon><Document /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics?.total || 0 }}</div>
              <div class="stat-label">全部任务</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="12" :sm="12" :md="6" :lg="6">
          <div class="stat-card todo">
            <div class="stat-icon"><el-icon><CircleCheck /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics?.todo || 0 }}</div>
              <div class="stat-label">待办</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="12" :sm="12" :md="6" :lg="6">
          <div class="stat-card in-progress">
            <div class="stat-icon"><el-icon><Loading /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics?.in_progress || 0 }}</div>
              <div class="stat-label">进行中</div>
            </div>
          </div>
        </el-col>
        <el-col :xs="12" :sm="12" :md="6" :lg="6">
          <div class="stat-card completed">
            <div class="stat-icon"><el-icon><Check /></el-icon></div>
            <div class="stat-info">
              <div class="stat-value">{{ statistics?.completed || 0 }}</div>
              <div class="stat-label">已完成</div>
            </div>
          </div>
        </el-col>
      </el-row>
    </div>
    
    <!-- 筛选和操作栏 -->
    <el-card class="filter-card" shadow="never">
      <div class="filter-row">
        <div class="filter-left">
          <el-input
            v-model="filter.keyword"
            placeholder="搜索任务..."
            clearable
            style="width: 200px"
            @input="handleFilterChange"
          >
            <template #prefix>
              <el-icon><Search /></el-icon>
            </template>
          </el-input>
          
          <el-select
            v-model="filter.status"
            placeholder="状态"
            clearable
            style="width: 120px"
            @change="handleFilterChange"
          >
            <el-option label="待办" value="todo" />
            <el-option label="进行中" value="in_progress" />
            <el-option label="已完成" value="completed" />
          </el-select>
          
          <el-select
            v-model="filter.priority"
            placeholder="优先级"
            clearable
            style="width: 120px"
            @change="handleFilterChange"
          >
            <el-option label="高" value="high" />
            <el-option label="中" value="medium" />
            <el-option label="低" value="low" />
          </el-select>
          
          <el-button @click="resetFilter">重置</el-button>
        </div>
        
        <el-button type="primary" @click="showCreateDialog">
          <el-icon><Plus /></el-icon>新建任务
        </el-button>
      </div>
    </el-card>
    
    <!-- 任务列表 -->
    <el-card class="task-list-card" shadow="never" v-loading="taskStore.loading">
      <el-empty v-if="taskStore.tasks.length === 0" description="暂无任务" />
      
      <div v-else class="task-list">
        <div
          v-for="task in taskStore.tasks"
          :key="task.id"
          class="task-item"
          @click="goToDetail(task.id)"
        >
          <div class="task-main">
            <div class="task-header">
              <h4 class="task-title">{{ task.title }}</h4>
              <div class="task-tags">
                <el-tag
                  :type="getStatusType(task.status)"
                  size="small"
                  effect="light"
                >
                  {{ getStatusLabel(task.status) }}
                </el-tag>
                <el-tag
                  :type="getPriorityType(task.priority)"
                  size="small"
                  effect="light"
                >
                  {{ getPriorityLabel(task.priority) }}
                </el-tag>
              </div>
            </div>
            <p class="task-desc" v-if="task.description">
              {{ task.description }}
            </p>
            <div class="task-meta">
              <span v-if="task.due_date" class="due-date">
                <el-icon><Calendar /></el-icon>
                {{ formatDate(task.due_date) }}
              </span>
              <span class="create-time">
                创建于 {{ formatDate(task.created_at) }}
              </span>
            </div>
          </div>
          
          <div class="task-actions" @click.stop>
            <el-button
              type="primary"
              link
              size="small"
              @click="handleEdit(task)"
            >
              编辑
            </el-button>
            <el-button
              type="danger"
              link
              size="small"
              @click="handleDelete(task)"
            >
              删除
            </el-button>
          </div>
        </div>
      </div>
    </el-card>
    
    <!-- 新建/编辑任务对话框 -->
    <el-dialog
      v-model="dialogVisible"
      :title="isEdit ? '编辑任务' : '新建任务'"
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
            :rows="3"
            placeholder="请输入任务描述（可选）"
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
          确定
        </el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted, computed } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import {
  Document,
  CircleCheck,
  Loading,
  Check,
  Search,
  Plus,
  Calendar
} from '@element-plus/icons-vue'
import { useTaskStore } from '@/stores/task'
import dayjs from 'dayjs'

const router = useRouter()
const taskStore = useTaskStore()
const formRef = ref(null)

// 筛选条件
const filter = reactive({
  keyword: '',
  status: '',
  priority: ''
})

// 对话框
const dialogVisible = ref(false)
const isEdit = ref(false)
const submitting = ref(false)
const currentTaskId = ref(null)

// 表单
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

const statistics = computed(() => taskStore.statistics)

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
  if (!date) return ''
  return dayjs(date).format('YYYY-MM-DD HH:mm')
}

// 加载数据
const loadData = async () => {
  await Promise.all([
    taskStore.fetchTasks(filter),
    taskStore.fetchStatistics()
  ])
}

// 筛选变化
const handleFilterChange = () => {
  taskStore.fetchTasks(filter)
}

// 重置筛选
const resetFilter = () => {
  filter.keyword = ''
  filter.status = ''
  filter.priority = ''
  handleFilterChange()
}

// 显示创建对话框
const showCreateDialog = () => {
  isEdit.value = false
  currentTaskId.value = null
  form.title = ''
  form.description = ''
  form.status = 'todo'
  form.priority = 'medium'
  form.due_date = null
  dialogVisible.value = true
}

// 编辑任务
const handleEdit = (task) => {
  isEdit.value = true
  currentTaskId.value = task.id
  form.title = task.title
  form.description = task.description || ''
  form.status = task.status
  form.priority = task.priority
  form.due_date = task.due_date
  dialogVisible.value = true
}

// 提交表单
const handleSubmit = async () => {
  if (!formRef.value) return
  
  await formRef.value.validate(async (valid) => {
    if (valid) {
      submitting.value = true
      try {
        if (isEdit.value) {
          await taskStore.updateTask(currentTaskId.value, form)
          ElMessage.success('任务更新成功')
        } else {
          await taskStore.createTask(form)
          ElMessage.success('任务创建成功')
        }
        dialogVisible.value = false
        await taskStore.fetchStatistics()
      } catch (error) {
        ElMessage.error(isEdit.value ? '更新失败' : '创建失败')
      } finally {
        submitting.value = false
      }
    }
  })
}

// 删除任务
const handleDelete = (task) => {
  ElMessageBox.confirm(
    `确定要删除任务"${task.title}"吗？`,
    '确认删除',
    {
      confirmButtonText: '删除',
      cancelButtonText: '取消',
      type: 'warning'
    }
  ).then(async () => {
    try {
      await taskStore.deleteTask(task.id)
      ElMessage.success('删除成功')
      await taskStore.fetchStatistics()
    } catch (error) {
      ElMessage.error('删除失败')
    }
  }).catch(() => {})
}

// 跳转到详情
const goToDetail = (id) => {
  router.push(`/tasks/${id}`)
}

onMounted(() => {
  loadData()
})
</script>

<style scoped>
.tasks-page {
  max-width: 1400px;
  margin: 0 auto;
}

.statistics-row {
  margin-bottom: 20px;
}

.stat-card {
  display: flex;
  align-items: center;
  padding: 20px;
  border-radius: 8px;
  background: #fff;
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
}

.stat-card.total {
  border-left: 4px solid #909399;
}

.stat-card.todo {
  border-left: 4px solid #409EFF;
}

.stat-card.in-progress {
  border-left: 4px solid #E6A23C;
}

.stat-card.completed {
  border-left: 4px solid #67C23A;
}

.stat-icon {
  width: 48px;
  height: 48px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 24px;
  margin-right: 16px;
}

.stat-card.total .stat-icon {
  background-color: #f4f4f5;
  color: #909399;
}

.stat-card.todo .stat-icon {
  background-color: #ecf5ff;
  color: #409EFF;
}

.stat-card.in-progress .stat-icon {
  background-color: #fdf6ec;
  color: #E6A23C;
}

.stat-card.completed .stat-icon {
  background-color: #f0f9eb;
  color: #67C23A;
}

.stat-value {
  font-size: 24px;
  font-weight: 600;
  color: #303133;
  line-height: 1;
  margin-bottom: 4px;
}

.stat-label {
  font-size: 14px;
  color: #909399;
}

.filter-card {
  margin-bottom: 20px;
}

.filter-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
}

.filter-left {
  display: flex;
  gap: 12px;
  flex-wrap: wrap;
}

.task-list-card {
  min-height: 400px;
}

.task-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.task-item {
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
  padding: 16px;
  background: #fff;
  border-radius: 8px;
  border: 1px solid #ebeef5;
  cursor: pointer;
  transition: all 0.3s;
}

.task-item:hover {
  box-shadow: 0 2px 12px 0 rgba(0, 0, 0, 0.1);
  border-color: #c6e2ff;
}

.task-main {
  flex: 1;
  min-width: 0;
}

.task-header {
  display: flex;
  align-items: center;
  gap: 12px;
  margin-bottom: 8px;
  flex-wrap: wrap;
}

.task-title {
  font-size: 16px;
  font-weight: 500;
  color: #303133;
  margin: 0;
}

.task-tags {
  display: flex;
  gap: 8px;
}

.task-desc {
  font-size: 14px;
  color: #606266;
  margin: 8px 0;
  line-height: 1.5;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.task-meta {
  display: flex;
  gap: 16px;
  font-size: 12px;
  color: #909399;
  margin-top: 8px;
}

.due-date {
  display: flex;
  align-items: center;
  gap: 4px;
}

.task-actions {
  display: flex;
  gap: 8px;
  margin-left: 16px;
}

@media (max-width: 768px) {
  .filter-left {
    width: 100%;
  }
  
  .filter-left .el-input,
  .filter-left .el-select {
    width: 100% !important;
  }
  
  .task-header {
    flex-direction: column;
    align-items: flex-start;
  }
  
  .task-actions {
    margin-left: 0;
    margin-top: 12px;
  }
  
  .task-item {
    flex-direction: column;
  }
}
</style>
