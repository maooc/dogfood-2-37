from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.core.security import get_current_active_user
from app.models.user import User


# 常用依赖
DBDependency = Depends(get_db)
CurrentUserDependency = Depends(get_current_active_user)
