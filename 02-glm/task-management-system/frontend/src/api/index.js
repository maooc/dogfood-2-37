import axios from 'axios'

const API_BASE_URL = '/api'

const apiClient = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json'
  }
})

apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('token')
    if (token) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error) => {
    return Promise.reject(error)
  }
)

apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      localStorage.removeItem('token')
      localStorage.removeItem('user')
      window.location.href = '/login'
    }
    return Promise.reject(error)
  }
)

export const api = {
  async register(userData) {
    const response = await apiClient.post('/users/register', userData)
    return response.data
  },

  async login(formData) {
    const response = await apiClient.post('/users/login', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    return response.data
  },

  async getCurrentUser(customToken = null) {
    const config = customToken ? {
      headers: { Authorization: `Bearer ${customToken}` }
    } : {}
    const response = await apiClient.get('/users/me', config)
    return response.data
  },

  async updateUser(userData) {
    const response = await apiClient.put('/users/me', userData)
    return response.data
  },

  async getTasks(params = {}) {
    const response = await apiClient.get('/tasks/', { params })
    return response.data
  },

  async getTask(taskId) {
    const response = await apiClient.get(`/tasks/${taskId}`)
    return response.data
  },

  async createTask(taskData) {
    const response = await apiClient.post('/tasks/', taskData)
    return response.data
  },

  async updateTask(taskId, taskData) {
    const response = await apiClient.put(`/tasks/${taskId}`, taskData)
    return response.data
  },

  async deleteTask(taskId) {
    await apiClient.delete(`/tasks/${taskId}`)
  }
}
