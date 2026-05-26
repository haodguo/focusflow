from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime
from uuid import UUID


# 请求模型
class UserCreate(BaseModel):
    email: EmailStr
    password: str
    name: str


class UserLogin(BaseModel):
    email: EmailStr
    password: str


class UserUpdate(BaseModel):
    name: Optional[str] = None
    avatar_url: Optional[str] = None


class UserSettingsUpdate(BaseModel):
    focus_duration_minutes: Optional[int] = None
    break_duration_minutes: Optional[int] = None
    notification_enabled: Optional[bool] = None
    settings: Optional[dict] = None


# 响应模型
class UserResponse(BaseModel):
    id: UUID
    email: str
    name: str
    avatar_url: Optional[str] = None
    focus_duration_minutes: int
    break_duration_minutes: int
    notification_enabled: bool
    current_streak: int
    longest_streak: int
    total_tasks_completed: int
    total_points: int
    level: int
    created_at: datetime

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class TokenPayload(BaseModel):
    sub: str
    exp: datetime
