import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import {
  getTasks as getTasksApi,
  getTask as getTaskApi,
  createTask as createTaskApi,
  updateTask as updateTaskApi,
  deleteTask as deleteTaskApi,
  getTaskStatistics
} from '@/api/task'

export const useTaskStore = defineStore('task', () => {
  // State
  const tasks = ref([])
  const currentTask = ref(null)
  const statistics = ref(null)
  const loading = ref(false)
  const total = ref(0)

  // Getters
  const taskList = computed(() => tasks.value)
  const taskCount = computed(() => total.value)
  const taskStats = computed(() => statistics.value)

  // Actions
  const fetchTasks = async (params = {}) => {
    loading.value = true
    try {
      const response = await getTasksApi(params)
      tasks.value = response
      total.value = response.length
      return response
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const fetchTask = async (id) => {
    loading.value = true
    try {
      const response = await getTaskApi(id)
      currentTask.value = response
      return response
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const createTask = async (taskData) => {
    loading.value = true
    try {
      const response = await createTaskApi(taskData)
      tasks.value.unshift(response)
      total.value++
      return response
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const updateTask = async (id, taskData) => {
    loading.value = true
    try {
      const response = await updateTaskApi(id, taskData)
      const index = tasks.value.findIndex(t => t.id === id)
      if (index !== -1) {
        tasks.value[index] = response
      }
      if (currentTask.value?.id === id) {
        currentTask.value = response
      }
      return response
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const deleteTask = async (id) => {
    loading.value = true
    try {
      await deleteTaskApi(id)
      tasks.value = tasks.value.filter(t => t.id !== id)
      total.value--
      if (currentTask.value?.id === id) {
        currentTask.value = null
      }
    } catch (error) {
      throw error
    } finally {
      loading.value = false
    }
  }

  const fetchStatistics = async () => {
    try {
      const response = await getTaskStatistics()
      statistics.value = response
      return response
    } catch (error) {
      throw error
    }
  }

  const clearCurrentTask = () => {
    currentTask.value = null
  }

  return {
    tasks,
    currentTask,
    statistics,
    loading,
    total,
    taskList,
    taskCount,
    taskStats,
    fetchTasks,
    fetchTask,
    createTask,
    updateTask,
    deleteTask,
    fetchStatistics,
    clearCurrentTask
  }
})
