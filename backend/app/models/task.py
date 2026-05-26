import uuid
from datetime import datetime

from sqlalchemy import Column, String, Integer, SmallInteger, DateTime, ForeignKey, ARRAY, JSON
from sqlalchemy.dialects.postgresql import UUID
from sqlalchemy.orm import relationship

from app.core.database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id", ondelete="CASCADE"), nullable=False)
    parent_task_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id", ondelete="CASCADE"), nullable=True)

    title = Column(String(500), nullable=False)
    description = Column(String, nullable=True)

    # 任务属性
    priority = Column(SmallInteger, default=3)  # 1=高, 2=中, 3=低
    status = Column(String(20), default="todo")  # todo, in_progress, done, cancelled
    estimated_minutes = Column(Integer, nullable=True)
    actual_minutes = Column(Integer, nullable=True)

    # 时间
    due_date = Column(DateTime, nullable=True)
    scheduled_date = Column(DateTime, nullable=True)
    completed_at = Column(DateTime, nullable=True)

    # AI 生成的元数据
    ai_metadata = Column(JSON, default={})

    # 标签
    tags = Column(ARRAY(String), default=[])

    # 排序
    sort_order = Column(Integer, default=0)

    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # 关系
    user = relationship("User", backref="tasks")
    subtasks = relationship("Task", backref="parent", remote_side=[id])
