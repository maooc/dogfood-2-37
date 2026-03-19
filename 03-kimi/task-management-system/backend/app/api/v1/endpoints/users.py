from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.schemas.user import User, UserUpdate
from app.services.user_service import user_service
from app.api.deps import DBDependency, CurrentUserDependency
from app.models.user import User as UserModel

router = APIRouter()


@router.get("/me", response_model=User)
def get_user_me(
    current_user: UserModel = CurrentUserDependency
):
    """获取当前用户信息"""
    return current_user


@router.put("/me", response_model=User)
def update_user_me(
    user_update: UserUpdate,
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """更新当前用户信息"""
    updated_user = user_service.update_user(db, current_user, user_update)
    return updated_user


@router.delete("/me", status_code=status.HTTP_204_NO_CONTENT)
def delete_user_me(
    db: Session = DBDependency,
    current_user: UserModel = CurrentUserDependency
):
    """删除当前用户"""
    db.delete(current_user)
    db.commit()
    return None
