from fastapi import APIRouter

from app.api.v1.endpoints import auth, users, tasks

api_router = APIRouter()

# 认证相关路由
api_router.include_router(auth.router, prefix="/auth", tags=["认证"])

# 用户相关路由
api_router.include_router(users.router, prefix="/users", tags=["用户"])

# 任务相关路由
api_router.include_router(tasks.router, prefix="/tasks", tags=["任务"])
