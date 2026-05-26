import json
from datetime import datetime, timedelta
from typing import Optional
from uuid import UUID

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from app.ai.client import chat_completion
from app.ai.prompts.decompose import get_decompose_prompt
from app.ai.prompts.emotion import get_emotion_prompt
from app.models.ai_log import AILog


# 简单的内存缓存
_cache: dict[str, dict] = {}
CACHE_TTL = timedelta(hours=1)


def _get_cache_key(prefix: str, *args) -> str:
    """生成缓存键"""
    return f"{prefix}:{':'.join(str(a) for a in args)}"


def _get_from_cache(key: str) -> Optional[dict]:
    """从缓存获取"""
    if key in _cache:
        entry = _cache[key]
        if datetime.utcnow() - entry["time"] < CACHE_TTL:
            return entry["data"]
        else:
            del _cache[key]
    return None


def _set_cache(key: str, data: dict):
    """设置缓存"""
    _cache[key] = {"data": data, "time": datetime.utcnow()}


async def log_ai_usage(
    db: AsyncSession,
    user_id: Optional[UUID],
    feature: str,
    model: str,
    usage: dict,
):
    """记录 AI 使用日志"""
    # DeepSeek 价格（参考）
    cost_per_1k_input = 0.00014  # $0.14 / 1M tokens
    cost_per_1k_output = 0.00028  # $0.28 / 1M tokens

    cost = (
        usage["prompt_tokens"] * cost_per_1k_input / 1000
        + usage["completion_tokens"] * cost_per_1k_output / 1000
    )

    log = AILog(
        user_id=user_id,
        feature=feature,
        model=model,
        prompt_tokens=usage["prompt_tokens"],
        completion_tokens=usage["completion_tokens"],
        cost_usd=cost,
    )
    db.add(log)


async def decompose_task(
    task: str,
    current_state: str = "",
    user_id: Optional[UUID] = None,
    db: Optional[AsyncSession] = None,
) -> dict:
    """分解任务为微步骤"""
    # 检查缓存
    cache_key = _get_cache_key("decompose", task, current_state)
    cached = _get_from_cache(cache_key)
    if cached:
        return cached

    # 调用 AI
    messages = get_decompose_prompt(task, current_state)
    result = await chat_completion(
        messages=messages,
        response_format={"type": "json_object"},
    )

    # 解析结果
    try:
        data = json.loads(result["content"])
    except json.JSONDecodeError:
        data = {
            "steps": [],
            "total_estimated_minutes": 0,
            "encouragement": "让我们一步一步来完成这个任务！",
        }

    # 记录日志
    if db and user_id:
        await log_ai_usage(db, user_id, "task_decompose", result["model"], result["usage"])

    # 设置缓存
    _set_cache(cache_key, data)

    return data


async def analyze_emotion(
    user_message: str,
    recent_tasks: list[dict] = None,
    user_id: Optional[UUID] = None,
    db: Optional[AsyncSession] = None,
) -> dict:
    """分析用户情绪"""
    messages = get_emotion_prompt(user_message, recent_tasks)
    result = await chat_completion(
        messages=messages,
        response_format={"type": "json_object"},
    )

    try:
        data = json.loads(result["content"])
    except json.JSONDecodeError:
        data = {
            "emotion": "未知",
            "energy_level": 3,
            "suggestion": "让我们先从一个小步骤开始",
            "encouragement": "你已经迈出了第一步，这很棒！",
            "micro_action": "深呼吸3次",
        }

    if db and user_id:
        await log_ai_usage(db, user_id, "emotion_analysis", result["model"], result["usage"])

    return data
