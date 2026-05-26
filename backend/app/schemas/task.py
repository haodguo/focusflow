from pydantic import BaseModel
from typing import Optional, List
from datetime import datetime
from uuid import UUID


# 请求模型
class TaskCreate(BaseModel):
    title: str
    description: Optional[str] = None
    priority: int = 3
    estimated_minutes: Optional[int] = None
    due_date: Optional[datetime] = None
    scheduled_date: Optional[datetime] = None
    tags: List[str] = []
    parent_task_id: Optional[UUID] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    priority: Optional[int] = None
    status: Optional[str] = None
    estimated_minutes: Optional[int] = None
    actual_minutes: Optional[int] = None
    due_date: Optional[datetime] = None
    scheduled_date: Optional[datetime] = None
    tags: Optional[List[str]] = None
    sort_order: Optional[int] = None


class TaskBatchReorder(BaseModel):
    task_ids: List[UUID]


# 响应模型
class TaskResponse(BaseModel):
    id: UUID
    user_id: UUID
    parent_task_id: Optional[UUID] = None
    title: str
    description: Optional[str] = None
    priority: int
    status: str
    estimated_minutes: Optional[int] = None
    actual_minutes: Optional[int] = None
    due_date: Optional[datetime] = None
    scheduled_date: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    ai_metadata: Optional[dict] = None
    tags: List[str] = []
    sort_order: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class TaskListResponse(BaseModel):
    items: List[TaskResponse]
    total: int
    page: int
    limit: int
