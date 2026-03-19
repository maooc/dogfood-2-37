from sqlalchemy.orm import Session
from sqlalchemy import or_
from typing import List, Optional
from app.models.task import Task, TaskStatus, TaskPriority
from app.models.user import User
from app.schemas.task import TaskCreate, TaskUpdate

class TaskService:
    def create_task(self, db: Session, task_in: TaskCreate, user: User):
        db_task = Task(**task_in.dict(), owner_id=user.id)
        db.add(db_task)
        db.commit()
        db.refresh(db_task)
        return db_task

    def get_task_by_id(self, db: Session, task_id: int, user: User):
        return db.query(Task).filter(Task.id == task_id, Task.owner_id == user.id).first()

    def get_tasks(
        self,
        db: Session,
        user: User,
        status: Optional[TaskStatus] = None,
        priority: Optional[TaskPriority] = None,
        keyword: Optional[str] = None,
        skip: int = 0,
        limit: int = 100
    ) -> List[Task]:
        query = db.query(Task).filter(Task.owner_id == user.id)
        
        if status:
            query = query.filter(Task.status == status)
        if priority:
            query = query.filter(Task.priority == priority)
        if keyword:
            query = query.filter(
                or_(
                    Task.title.contains(keyword),
                    Task.description.contains(keyword)
                )
            )
        
        return query.order_by(Task.created_at.desc()).offset(skip).limit(limit).all()

    def update_task(self, db: Session, task: Task, task_in: TaskUpdate):
        update_data = task_in.dict(exclude_unset=True)
        for field, value in update_data.items():
            setattr(task, field, value)
        db.commit()
        db.refresh(task)
        return task

    def delete_task(self, db: Session, task: Task):
        db.delete(task)
        db.commit()
        return task

task_service = TaskService()
