from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routers import users, tasks
from .utils.logger import setup_logger

app = FastAPI(
    title="任务管理系统 API",
    description="一个完整的任务管理系统后端API",
    version="1.0.0"
)

setup_logger()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(users.router, prefix="/api/users", tags=["用户"])
app.include_router(tasks.router, prefix="/api/tasks", tags=["任务"])


@app.get("/")
async def root():
    return {"message": "任务管理系统 API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}
