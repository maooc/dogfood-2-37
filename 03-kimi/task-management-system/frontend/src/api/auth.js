import request from './request'

// 登录
export const login = (data) => {
  const params = new URLSearchParams()
  params.append('username', data.username)
  params.append('password', data.password)
  
  return request.post('/auth/login', params, {
    headers: {
      'Content-Type': 'application/x-www-form-urlencoded'
    }
  })
}

// 注册
export const register = (data) => {
  return request.post('/auth/register', data)
}

// 退出登录
export const logout = () => {
  return request.post('/auth/logout')
}

// 获取当前用户信息
export const getCurrentUser = () => {
  return request.get('/auth/me')
}

// 更新用户信息
export const updateUser = (data) => {
  return request.put('/users/me', data)
}

// 删除用户
export const deleteUser = () => {
  return request.delete('/users/me')
}
