# 任务管理系统

一个完整的全栈任务管理系统，采用前后端分离架构。

## 技术栈

### 后端
- Python 3.8+
- FastAPI
- SQLAlchemy
- SQLite
- JWT 认证

### 前端
- Vue 3
- Vite
- Pinia (状态管理)
- Vue Router
- Axios

## 项目结构

```
task-management-system/
├── backend/                 # 后端代码
│   ├── app/
│   │   ├── main.py         # FastAPI 应用入口
│   │   ├── config.py       # 配置文件
│   │   ├── database.py     # 数据库连接
│   │   ├── models.py       # 数据库模型
│   │   ├── schemas.py      # Pydantic 模型
│   │   ├── auth.py         # JWT 认证
│   │   ├── routers/        # API 路由
│   │   │   ├── users.py    # 用户相关 API
│   │   │   └── tasks.py    # 任务相关 API
│   │   └── utils/          # 工具函数
│   ├── tests/              # 测试文件
│   ├── requirements.txt    # Python 依赖
│   └── init_db.py          # 数据库初始化脚本
├── frontend/               # 前端代码
│   ├── src/
│   │   ├── api/           # API 调用
│   │   ├── assets/        # 静态资源
│   │   ├── components/    # Vue 组件
│   │   ├── router/        # 路由配置
│   │   ├── store/         # 状态管理
│   │   ├── views/         # 页面组件
│   │   ├── App.vue        # 根组件
│   │   └── main.js        # 入口文件
│   ├── index.html
│   ├── package.json       # Node.js 依赖
│   └── vite.config.js     # Vite 配置
└── README.md
```

## 功能特性

### 用户管理
- 用户注册
- 用户登录
- 用户信息获取
- 用户信息修改
- JWT 认证

### 任务管理
- 创建任务
- 查看任务列表
- 查看任务详情
- 更新任务
- 删除任务
- 按状态筛选
- 按优先级筛选
- 关键字搜索

### 任务字段
- 标题
- 描述
- 状态（待处理、进行中、已完成）
- 优先级（低、中、高）
- 截止时间
- 创建时间
- 更新时间

## 快速开始

### 环境要求
- Python 3.8+
- Node.js 16+
- npm 或 yarn

### 后端启动

1. 进入后端目录
```bash
cd backend
```

2. 创建虚拟环境（推荐）
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

3. 安装依赖
```bash
pip install -r requirements.txt
```

4. 初始化数据库
```bash
python init_db.py
```

5. 启动后端服务
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 http://localhost:8000 启动

API 文档地址：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

### 前端启动

1. 进入前端目录
```bash
cd frontend
```

2. 安装依赖
```bash
npm install
# 或
yarn install
```

3. 启动开发服务器
```bash
npm run dev
# 或
yarn dev
```

前端服务将在 http://localhost:5173 启动

### 生产环境构建

前端构建：
```bash
cd frontend
npm run build
```

构建产物将在 `frontend/dist` 目录下。

## API 接口文档

### 用户相关

#### 注册
- POST `/api/users/register`
- 请求体：
```json
{
  "username": "string",
  "email": "string",
  "password": "string"
}
```

#### 登录
- POST `/api/users/login`
- 请求体：FormData (username, password)
- 返回：JWT Token

#### 获取当前用户信息
- GET `/api/users/me`
- 需要：Authorization Header (Bearer Token)

#### 更新用户信息
- PUT `/api/users/me`
- 需要：Authorization Header (Bearer Token)
- 请求体：
```json
{
  "username": "string",
  "email": "string"
}
```

### 任务相关

#### 获取任务列表
- GET `/api/tasks/`
- 需要：Authorization Header (Bearer Token)
- 查询参数：
  - status: 任务状态筛选
  - priority: 优先级筛选
  - keyword: 关键字搜索
  - skip: 分页偏移
  - limit: 分页限制

#### 创建任务
- POST `/api/tasks/`
- 需要：Authorization Header (Bearer Token)
- 请求体：
```json
{
  "title": "string",
  "description": "string",
  "status": "pending",
  "priority": "medium",
  "due_date": "2024-01-01T00:00:00"
}
```

#### 获取任务详情
- GET `/api/tasks/{task_id}`
- 需要：Authorization Header (Bearer Token)

#### 更新任务
- PUT `/api/tasks/{task_id}`
- 需要：Authorization Header (Bearer Token)
- 请求体：同创建任务

#### 删除任务
- DELETE `/api/tasks/{task_id}`
- 需要：Authorization Header (Bearer Token)

## 测试

### 后端测试
```bash
cd backend
pytest
```

### 测试账号
系统初始化时会创建测试账号：
- 用户名：admin
- 密码：admin123

## 配置说明

### 后端配置
在 `backend/app/config.py` 中可以配置：
- SECRET_KEY: JWT 密钥（生产环境请修改）
- ALGORITHM: JWT 加密算法
- ACCESS_TOKEN_EXPIRE_MINUTES: Token 过期时间
- DATABASE_URL: 数据库连接地址

也可以通过环境变量或 `.env` 文件配置。

### 前端配置
在 `frontend/vite.config.js` 中可以配置：
- 开发服务器端口
- API 代理地址

## 开发说明

### 数据库迁移
如果修改了数据库模型，需要重新初始化数据库：
```bash
cd backend
rm task_management.db  # 删除旧数据库
python init_db.py      # 重新初始化
```

### CORS 配置
后端已配置允许所有来源的 CORS，生产环境请根据需要修改 `backend/app/main.py` 中的 CORS 配置。

### 日志
后端使用 Python 标准库 logging，日志输出到控制台。

## 许可证

MIT License
