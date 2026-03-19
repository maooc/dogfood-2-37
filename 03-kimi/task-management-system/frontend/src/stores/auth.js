import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import { login as loginApi, register as registerApi, getCurrentUser } from '@/api/auth'

export const useAuthStore = defineStore('auth', () => {
  // State
  const token = ref(localStorage.getItem('token') || '')
  const user = ref(null)
  const loading = ref(false)

  // Getters
  const isAuthenticated = computed(() => !!token.value)
  const currentUser = computed(() => user.value)

  // Actions
  const setToken = (newToken) => {
    token.value = newToken
    localStorage.setItem('token', newToken)
  }

  const clearToken = () => {
    token.value = ''
    user.value = null
    localStorage.removeItem('token')
  }

  const login = async (credentials) => {
    loading.value = true
    try {
      const response = await loginApi(credentials)
      setToken(response.access_token)
      await fetchUser()
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        message: error.response?.data?.detail || '登录失败'
      }
    } finally {
      loading.value = false
    }
  }

  const register = async (userData) => {
    loading.value = true
    try {
      await registerApi(userData)
      return { success: true }
    } catch (error) {
      return { 
        success: false, 
        message: error.response?.data?.detail || '注册失败'
      }
    } finally {
      loading.value = false
    }
  }

  const fetchUser = async () => {
    try {
      const response = await getCurrentUser()
      user.value = response
      return response
    } catch (error) {
      clearToken()
      throw error
    }
  }

  const logout = () => {
    clearToken()
  }

  const updateUser = (userData) => {
    user.value = { ...user.value, ...userData }
  }

  // 初始化时如果有token，获取用户信息
  const init = async () => {
    if (token.value) {
      try {
        await fetchUser()
      } catch {
        clearToken()
      }
    }
  }

  return {
    token,
    user,
    loading,
    isAuthenticated,
    currentUser,
    login,
    register,
    logout,
    fetchUser,
    updateUser,
    init
  }
})
