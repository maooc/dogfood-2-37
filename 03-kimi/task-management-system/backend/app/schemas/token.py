from pydantic import BaseModel
from typing import Optional


class Token(BaseModel):
    """令牌响应模型"""
    access_token: str
    token_type: str = "bearer"
    expires_in: int


class TokenPayload(BaseModel):
    """令牌载荷模型"""
    sub: Optional[str] = None
    exp: Optional[int] = None
