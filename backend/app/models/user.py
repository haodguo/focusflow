import uuid
from datetime import datetime

from sqlalchemy import Column, String, Integer, Boolean, DateTime, JSON
from sqlalchemy.dialects.postgresql import UUID

from app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    email = Column(String(255), unique=True, nullable=False, index=True)
    name = Column(String(100), nullable=False)
    avatar_url = Column(String, nullable=True)
    password_hash = Column(String(255), nullable=True)
    oauth_provider = Column(String(50), nullable=True)
    oauth_id = Column(String(255), nullable=True)

    # 用户设置
    settings = Column(JSON, default={})

    # ADHD 相关设置
    focus_duration_minutes = Column(Integer, default=25)
    break_duration_minutes = Column(Integer, default=5)
    notification_enabled = Column(Boolean, default=True)

    # 统计
    current_streak = Column(Integer, default=0)
    longest_streak = Column(Integer, default=0)
    total_tasks_completed = Column(Integer, default=0)
    total_points = Column(Integer, default=0)
    level = Column(Integer, default=1)

    # 时间戳
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
