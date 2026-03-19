import request from './request'

// 获取任务列表
export const getTasks = (params = {}) => {
  return request.get('/tasks', { params })
}

// 获取任务详情
export const getTask = (id) => {
  return request.get(`/tasks/${id}`)
}

// 创建任务
export const createTask = (data) => {
  return request.post('/tasks', data)
}

// 更新任务
export const updateTask = (id, data) => {
  return request.put(`/tasks/${id}`, data)
}

// 删除任务
export const deleteTask = (id) => {
  return request.delete(`/tasks/${id}`)
}

// 获取任务统计
export const getTaskStatistics = () => {
  return request.get('/tasks/statistics')
}
