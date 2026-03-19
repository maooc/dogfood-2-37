from typing import List, Optional
from sqlalchemy.orm import Session
from sqlalchemy import or_
from fastapi import HTTPException, status

from app.models.task import Task, TaskStatus, TaskPriority
from app.models.user import User
from app.schemas.task import TaskCreate, TaskUpdate, TaskFilter


class TaskService:
    """任务服务类"""
    
    @staticmethod
    def get_task_by_id(db: Session, task_id: int, owner_id: int) -> Optional[Task]:
        """根据ID获取任务"""
        return db.query(Task).filter(Task.id == task_id, Task.owner_id == owner_id).first()
    
    @staticmethod
    def get_tasks(
        db: Session,
        owner_id: int,
        task_filter: TaskFilter
    ) -> tuple[List[Task], int]:
        """获取任务列表（支持筛选）"""
        query = db.query(Task).filter(Task.owner_id == owner_id)
        
        # 按状态筛选
        if task_filter.status:
            query = query.filter(Task.status == task_filter.status)
        
        # 按优先级筛选
        if task_filter.priority:
            query = query.filter(Task.priority == task_filter.priority)
        
        # 按关键字筛选（标题或描述）
        if task_filter.keyword:
            keyword = f"%{task_filter.keyword}%"
            query = query.filter(
                or_(
                    Task.title.ilike(keyword),
                    Task.description.ilike(keyword)
                )
            )
        
        # 获取总数
        total = query.count()
        
        # 分页
        tasks = query.offset(task_filter.skip).limit(task_filter.limit).all()
        
        return tasks, total
    
    @staticmethod
    def create_task(db: Session, task_create: TaskCreate, owner_id: int) -> Task:
        """创建任务"""
        db_task = Task(
            title=task_create.title,
            description=task_create.description,
            status=task_create.status,
            priority=task_create.priority,
            due_date=task_create.due_date,
            owner_id=owner_id
        )
        
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        
        return db_task
    
    @staticmethod
    def update_task(
        db: Session,
        task: Task,
        task_update: TaskUpdate
    ) -> Task:
        """更新任务"""
        update_data = task_update.model_dump(exclude_unset=True)
        
        for field, value in update_data.items():
            setattr(task, field, value)
        
        db.commit()
        db.refresh(task)
        return task
    
    @staticmethod
    def delete_task(db: Session, task: Task) -> None:
        """删除任务"""
        db.delete(task)
        db.commit()
    
    @staticmethod
    def get_task_statistics(db: Session, owner_id: int) -> dict:
        """获取任务统计信息"""
        total = db.query(Task).filter(Task.owner_id == owner_id).count()
        todo = db.query(Task).filter(
            Task.owner_id == owner_id,
            Task.status == TaskStatus.TODO
        ).count()
        in_progress = db.query(Task).filter(
            Task.owner_id == owner_id,
            Task.status == TaskStatus.IN_PROGRESS
        ).count()
        completed = db.query(Task).filter(
            Task.owner_id == owner_id,
            Task.status == TaskStatus.COMPLETED
        ).count()
        
        return {
            "total": total,
            "todo": todo,
            "in_progress": in_progress,
            "completed": completed
        }


task_service = TaskService()
