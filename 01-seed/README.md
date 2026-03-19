# 任务管理系统

一个完整的全栈任务管理应用，使用 Python + FastAPI 后端和 Vue 3 + Vite 前端。

## 技术栈

### 后端
- Python 3.8+
- FastAPI 0.104.1
- SQLAlchemy 2.0.23（ORM）
- SQLite（数据库）
- JWT（身份认证）
- uvicorn（ASGI 服务器）

### 前端
- Vue 3.3.8
- Vite 5.0.2
- Vue Router 4.2.5
- Pinia 2.1.7（状态管理）
- Axios 1.6.2（HTTP 客户端）
- Sass 1.69.5（样式）

## 功能特性

1. **用户认证**
   - 用户注册
   - 用户登录/退出
   - JWT Token 认证

2. **用户管理**
   - 获取当前用户信息
   - 修改用户信息

3. **任务管理**
   - 创建任务
   - 查看任务列表
   - 查看任务详情
   - 编辑任务
   - 删除任务
   - 按状态、优先级、关键字筛选任务

4. **任务字段**
   - 标题
   - 描述
   - 状态（待处理/进行中/已完成/已取消）
   - 优先级（低/中/高/紧急）
   - 截止时间
   - 创建时间
   - 更新时间

5. **前端页面**
   - 登录页
   - 注册页
   - 任务列表页（带筛选功能）
   - 任务详情页
   - 任务创建/编辑页
   - 个人中心页

6. **响应式设计**
   - 桌面端适配
   - 移动端适配

## 项目结构

```
task-management-system/
├── backend/                 # 后端项目
│   ├── app/
│   │   ├── api/            # API 路由
│   │   │   ├── auth.py     # 认证接口
│   │   │   ├── users.py    # 用户接口
│   │   │   └── tasks.py    # 任务接口
│   │   ├── core/           # 核心配置
│   │   │   ├── config.py   # 配置文件
│   │   │   └── security.py # 安全认证
│   │   ├── db/             # 数据库
│   │   │   └── database.py # 数据库连接
│   │   ├── models/         # 数据模型
│   │   │   ├── user.py     # 用户模型
│   │   │   └── task.py     # 任务模型
│   │   ├── schemas/        # Pydantic 模型
│   │   │   ├── user.py
│   │   │   └── task.py
│   │   ├── services/       # 业务逻辑
│   │   │   ├── user_service.py
│   │   │   └── task_service.py
│   │   └── main.py         # 应用入口
│   ├── tests/              # 测试
│   ├── requirements.txt    # Python 依赖
│   └── task_management.db # SQLite 数据库（自动创建）
└── frontend/               # 前端项目
    ├── src/
    │   ├── assets/         # 静态资源
    │   ├── components/     # 公共组件
    │   ├── router/         # 路由配置
    │   ├── store/          # 状态管理
    │   ├── utils/          # 工具函数
    │   ├── views/          # 页面组件
    │   ├── App.vue
    │   └── main.js
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## 快速开始

### 后端启动

1. 进入后端目录：
```bash
cd backend
```

2. 创建虚拟环境（可选）：
```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate  # Windows
```

3. 安装依赖：
```bash
pip install -r requirements.txt
```

4. 启动后端服务器：
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

后端服务将在 `http://localhost:8000` 启动

5. 查看 API 文档：
   - Swagger UI: `http://localhost:8000/docs`
   - ReDoc: `http://localhost:8000/redoc`

### 前端启动

1. 进入前端目录：
```bash
cd frontend
```

2. 安装依赖：
```bash
npm install
```

3. 启动开发服务器：
```bash
npm run dev
```

前端应用将在 `http://localhost:5173` 启动

4. 构建生产版本：
```bash
npm run build
```

## API 接口

### 认证接口
- `POST /api/v1/auth/register` - 用户注册
- `POST /api/v1/auth/login` - 用户登录

### 用户接口
- `GET /api/v1/users/me` - 获取当前用户信息
- `PUT /api/v1/users/me` - 更新当前用户信息

### 任务接口
- `GET /api/v1/tasks` - 获取任务列表（支持筛选）
- `GET /api/v1/tasks/{task_id}` - 获取任务详情
- `POST /api/v1/tasks` - 创建任务
- `PUT /api/v1/tasks/{task_id}` - 更新任务
- `DELETE /api/v1/tasks/{task_id}` - 删除任务

## 数据库初始化

首次启动后端服务时，SQLite 数据库 `task_management.db` 将自动创建，并初始化所有必要的表结构。

## 配置说明

### 后端配置
后端配置文件位于 `backend/app/core/config.py`：
- `SECRET_KEY`: JWT 加密密钥（生产环境请更换）
- `ALGORITHM`: JWT 加密算法
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token 过期时间（分钟）
- `CORS_ORIGINS`: 允许跨域的源地址

### 前端配置
前端配置文件位于 `frontend/vite.config.js`：
- `server.port`: 开发服务器端口
- `server.proxy`: API 代理配置（默认代理到 `http://localhost:8000`）

## 开发说明

### 后端开发
- 入口文件：`backend/app/main.py`
- API 路由添加：在 `backend/app/api/` 目录下添加新的路由文件，然后在 `main.py` 中注册
- 数据模型修改：修改 `backend/app/models/` 下的文件，SQLite 数据库会在下次启动时自动迁移（开发环境）

### 前端开发
- 入口文件：`frontend/src/main.js`
- 路由配置：`frontend/src/router/index.js`
- 状态管理：`frontend/src/store/`
- 页面组件：`frontend/src/views/`
- API 请求：`frontend/src/utils/api.js`

## 生产部署

### 后端部署
1. 安装生产依赖：
```bash
pip install uvicorn gunicorn
```

2. 使用 Gunicorn 启动：
```bash
gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### 前端部署
1. 构建生产版本：
```bash
npm run build
```

2. 将 `dist` 目录部署到静态文件服务器（Nginx、CDN 等）

## 常见问题

### 后端端口冲突
如果 8000 端口被占用，可以修改启动命令：
```bash
uvicorn app.main:app --reload --port 8001
```

同时需要修改前端 `vite.config.js` 中的代理端口。

### 前端端口冲突
如果 5173 端口被占用，可以修改 `package.json` 中的启动命令：
```json
"dev": "vite --port 5174"
```

### 跨域问题
确保后端 `CORS_ORIGINS` 配置包含前端地址，或者设置为 `["*"]` 允许所有来源（生产环境不推荐）。

## 许可证

MIT
