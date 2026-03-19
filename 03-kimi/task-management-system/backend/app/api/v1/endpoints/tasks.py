from typing import List
from fastapi import APIRouter, Depends, HTTPException, status, Query
from sqlalchemy.orm import Session

from app.schemas.task import Task, TaskCreate, TaskUpdate, TaskFilter, TaskStatus, TaskPriority
from app.services.task_service import task_service
from app.api.deps import DBDependency, CurrentUserDependency
from app.models.user import User as UserModel

router = APIRouter()


@router.get("/statistics")
def get_task_statistics(
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """获取任务统计信息"""
    return task_service.get_task_statistics(db, current_user.id)


@router.get("", response_model=List[Task])
def get_tasks(
    status: TaskStatus = Query(None, description="按状态筛选"),
    priority: TaskPriority = Query(None, description="按优先级筛选"),
    keyword: str = Query(None, description="按关键字筛选"),
    skip: int = Query(0, ge=0, description="跳过数量"),
    limit: int = Query(100, ge=1, le=1000, description="返回数量限制"),
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """获取任务列表"""
    task_filter = TaskFilter(
        status=status,
        priority=priority,
        keyword=keyword,
        skip=skip,
        limit=limit
    )
    tasks, total = task_service.get_tasks(db, current_user.id, task_filter)
    return tasks


@router.post("", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    task_create: TaskCreate,
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """创建任务"""
    task = task_service.create_task(db, task_create, current_user.id)
    return task


@router.get("/{task_id}", response_model=Task)
def get_task(
    task_id: int,
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """获取任务详情"""
    task = task_service.get_task_by_id(db, task_id, current_user.id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="任务不存在"
        )
    return task


@router.put("/{task_id}", response_model=Task)
def update_task(
    task_id: int,
    task_update: TaskUpdate,
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """更新任务"""
    task = task_service.get_task_by_id(db, task_id, current_user.id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="任务不存在"
        )
    
    updated_task = task_service.update_task(db, task, task_update)
    return updated_task


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    task_id: int,
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """删除任务"""
    task = task_service.get_task_by_id(db, task_id, current_user.id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="任务不存在"
        )
    
    task_service.delete_task(db, task)
    return None
