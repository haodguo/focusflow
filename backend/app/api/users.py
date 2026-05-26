from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.schemas.user import UserResponse, UserUpdate, UserSettingsUpdate

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=UserResponse)
async def get_current_user_info(current_user: User = Depends(get_current_user)):
    """获取当前用户信息"""
    return current_user


@router.patch("/me", response_model=UserResponse)
async def update_current_user(
    user_in: UserUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """更新当前用户信息"""
    if user_in.name is not None:
        current_user.name = user_in.name
    if user_in.avatar_url is not None:
        current_user.avatar_url = user_in.avatar_url

    await db.flush()
    await db.refresh(current_user)
    return current_user


@router.patch("/me/settings", response_model=UserResponse)
async def update_user_settings(
    settings_in: UserSettingsUpdate,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """更新用户设置"""
    if settings_in.focus_duration_minutes is not None:
        current_user.focus_duration_minutes = settings_in.focus_duration_minutes
    if settings_in.break_duration_minutes is not None:
        current_user.break_duration_minutes = settings_in.break_duration_minutes
    if settings_in.notification_enabled is not None:
        current_user.notification_enabled = settings_in.notification_enabled
    if settings_in.settings is not None:
        current_user.settings = settings_in.settings

    await db.flush()
    await db.refresh(current_user)
    return current_user


@router.get("/me/stats")
async def get_user_stats(current_user: User = Depends(get_current_user)):
    """获取用户统计数据"""
    return {
        "current_streak": current_user.current_streak,
        "longest_streak": current_user.longest_streak,
        "total_tasks_completed": current_user.total_tasks_completed,
        "total_points": current_user.total_points,
        "level": current_user.level,
    }
