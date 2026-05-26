from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from pydantic import BaseModel
from typing import Optional

from app.core.database import get_db
from app.core.security import get_current_user
from app.models.user import User
from app.models.task import Task
from app.services.ai_service import decompose_task, analyze_emotion

router = APIRouter(prefix="/ai", tags=["ai"])


class DecomposeRequest(BaseModel):
    task: str
    current_state: str = ""


class MoodAnalysisRequest(BaseModel):
    message: str


@router.post("/decompose")
async def decompose(
    request: DecomposeRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """AI 任务分解"""
    if not request.task.strip():
        raise HTTPException(status_code=400, detail="Task cannot be empty")

    result = await decompose_task(
        task=request.task,
        current_state=request.current_state,
        user_id=current_user.id,
        db=db,
    )

    return result


@router.post("/mood-analysis")
async def mood_analysis(
    request: MoodAnalysisRequest,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
):
    """AI 情绪分析"""
    if not request.message.strip():
        raise HTTPException(status_code=400, detail="Message cannot be empty")

    # 获取用户最近的任务
    result = await db.execute(
        select(Task)
        .where(Task.user_id == current_user.id)
        .order_by(Task.created_at.desc())
        .limit(5)
    )
    recent_tasks = result.scalars().all()
    task_list = [{"title": t.title, "status": t.status} for t in recent_tasks]

    analysis = await analyze_emotion(
        user_message=request.message,
        recent_tasks=task_list,
        user_id=current_user.id,
        db=db,
    )

    return analysis
