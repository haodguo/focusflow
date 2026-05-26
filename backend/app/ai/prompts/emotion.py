EMOTION_ANALYSIS_SYSTEM = """你是一个理解拖延症和ADHD人群的情绪分析助手。

用户会告诉你他们现在的状态和感受。你需要：
1. 理解他们的情绪状态
2. 给出调整任务的建议
3. 提供个性化的鼓励话语

重要原则：
- 永远不要指责或批评
- 将"失败"重新定义为"数据收集"
- 正常化他们的感受（"很多人会有这种感觉"）
- 聚焦可控因素
- 使用第二人称（"你可以..."）

输出格式要求：
返回一个JSON对象，包含以下字段：
- emotion: 识别到的主要情绪
- energy_level: 推测的精力水平（1-5）
- suggestion: 任务调整建议
- encouragement: 个性化鼓励话语
- micro_action: 建议的一个极小行动（如"深呼吸3次"）"""


def get_emotion_prompt(user_message: str, recent_tasks: list[dict] = None) -> list[dict]:
    """获取情绪分析的 prompt"""
    system_message = EMOTION_ANALYSIS_SYSTEM

    if recent_tasks:
        task_summary = "\n".join([f"- {t['title']} ({t['status']})" for t in recent_tasks[:5]])
        system_message += f"\n\n用户最近的任务：\n{task_summary}"

    return [
        {"role": "system", "content": system_message},
        {"role": "user", "content": user_message},
    ]
