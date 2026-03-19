# 任务管理系统

一个基于 FastAPI + Vue 3 的全栈任务管理应用，支持用户认证、任务 CRUD、筛选搜索等功能。

## 技术栈

### 后端
- **FastAPI** - 现代、快速的 Python Web 框架
- **SQLAlchemy** - ORM 数据库操作
- **SQLite** - 轻量级数据库
- **JWT** - 用户认证
- **Pydantic** - 数据验证

### 前端
- **Vue 3** - 渐进式 JavaScript 框架
- **Vite** - 下一代前端构建工具
- **Element Plus** - UI 组件库
- **Pinia** - 状态管理
- **Axios** - HTTP 客户端
- **Vue Router** - 路由管理

## 项目结构

```
task-management-system/
├── backend/                 # 后端项目
│   ├── app/
│   │   ├── api/            # API 路由
│   │   │   ├── deps.py     # 依赖注入
│   │   │   └── v1/
│   │   │       ├── api.py
│   │   │       └── endpoints/
│   │   │           ├── auth.py      # 认证相关
│   │   │           ├── users.py     # 用户相关
│   │   │           └── tasks.py     # 任务相关
│   │   ├── core/           # 核心配置
│   │   │   ├── config.py   # 配置项
│   │   │   └── security.py # 安全相关
│   │   ├── db/             # 数据库
│   │   │   └── session.py  # 会话管理
│   │   ├── models/         # 数据模型
│   │   │   ├── user.py
│   │   │   └── task.py
│   │   ├── schemas/        # Pydantic 模型
│   │   │   ├── user.py
│   │   │   ├── task.py
│   │   │   └── token.py
│   │   ├── services/       # 业务逻辑
│   │   │   ├── user_service.py
│   │   │   └── task_service.py
│   │   ├── tests/          # 测试
│   │   │   └── test_main.py
│   │   └── main.py         # 应用入口
│   ├── requirements.txt
│   ├── pytest.ini
│   └── .env.example
│
└── frontend/               # 前端项目
    ├── src/
    │   ├── api/            # API 请求
    │   │   ├── request.js  # axios 配置
    │   │   ├── auth.js     # 认证接口
    │   │   └── task.js     # 任务接口
    │   ├── assets/         # 静态资源
    │   ├── components/     # 组件
    │   ├── router/         # 路由配置
    │   │   └── index.js
    │   ├── stores/         # Pinia 状态
    │   │   ├── auth.js
    │   │   └── task.js
    │   ├── views/          # 页面视图
    │   │   ├── Login.vue
    │   │   ├── Register.vue
    │   │   ├── Layout.vue
    │   │   ├── Tasks.vue
    │   │   ├── TaskDetail.vue
    │   │   ├── Profile.vue
    │   │   └── NotFound.vue
    │   ├── App.vue
    │   └── main.js
    ├── public/
    ├── package.json
    ├── vite.config.js
    └── index.html
```

## 快速开始

### 1. 克隆项目

```bash
cd task-management-system
```

### 2. 启动后端

```bash
cd backend

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 启动服务
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

API 文档地址：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 3. 启动前端

```bash
cd frontend

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

前端服务将在 http://localhost:5173 启动

### 4. 访问应用

打开浏览器访问 http://localhost:5173

## 功能特性

### 用户功能
- ✅ 用户注册/登录/退出
- ✅ JWT Token 认证
- ✅ 用户信息查看与修改
- ✅ 密码修改

### 任务功能
- ✅ 创建任务（标题、描述、状态、优先级、截止时间）
- ✅ 查看任务列表
- ✅ 查看任务详情
- ✅ 编辑任务
- ✅ 删除任务
- ✅ 按状态筛选（待办/进行中/已完成）
- ✅ 按优先级筛选（高/中/低）
- ✅ 按关键字搜索
- ✅ 任务统计面板

### 其他特性
- ✅ 响应式设计，支持移动端
- ✅ 美观的 UI 界面
- ✅ 表单验证
- ✅ 错误处理
- ✅ 加载状态
- ✅ 操作确认提示

## API 接口

### 认证接口
- `POST /api/v1/auth/register` - 用户注册
- `POST /api/v1/auth/login` - 用户登录
- `POST /api/v1/auth/logout` - 退出登录
- `GET /api/v1/auth/me` - 获取当前用户信息

### 用户接口
- `GET /api/v1/users/me` - 获取用户信息
- `PUT /api/v1/users/me` - 更新用户信息
- `DELETE /api/v1/users/me` - 删除用户

### 任务接口
- `GET /api/v1/tasks` - 获取任务列表（支持筛选）
- `POST /api/v1/tasks` - 创建任务
- `GET /api/v1/tasks/{id}` - 获取任务详情
- `PUT /api/v1/tasks/{id}` - 更新任务
- `DELETE /api/v1/tasks/{id}` - 删除任务
- `GET /api/v1/tasks/statistics` - 获取任务统计

## 运行测试

```bash
cd backend

# 运行所有测试
pytest

# 运行测试并显示详细信息
pytest -v

# 运行特定测试
pytest app/tests/test_main.py::TestAuth
```

## 配置说明

### 后端配置 (.env)

```env
# 数据库配置
DATABASE_URL=sqlite:///./task_management.db

# JWT配置
SECRET_KEY=your-secret-key-here-change-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=1440

# CORS配置
CORS_ORIGINS=http://localhost:5173,http://127.0.0.1:5173
```

### 前端配置 (vite.config.js)

开发环境代理配置：
```javascript
server: {
  proxy: {
    '/api': {
      target: 'http://localhost:8000',
      changeOrigin: true,
    },
  },
}
```

## 部署说明

### 后端部署

1. 设置环境变量 `SECRET_KEY` 为安全的随机字符串
2. 使用生产级服务器（如 Gunicorn + Uvicorn）：
   ```bash
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
   ```

### 前端部署

1. 构建生产版本：
   ```bash
   npm run build
   ```
2. 将 `dist` 目录部署到静态文件服务器

## 开发计划

- [ ] 任务分类/标签
- [ ] 任务附件上传
- [ ] 任务提醒通知
- [ ] 任务分享协作
- [ ] 数据导出功能
- [ ] 暗黑模式

## 许可证

MIT License
