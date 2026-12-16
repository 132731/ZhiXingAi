"""
Router 查询工具（占位）
实际实现在第四章
"""
from langchain.tools import tool


@tool
def query_destination_info(destination: str) -> str:
    """
    查询目的地详细信息（并行查询多个源）

    此工具会调用 Router，并行执行：
    1. 探索 Agent：从 RAG 系统检索景点攻略
    2. 天气 Agent：查询实时天气信息

    参数：
    - destination: 目的地名称

    返回：
    - 综合的目的地信息（景点 + 天气）
    """

    # TODO: 第四章实现 Router 逻辑
    return f"📍 {destination} 信息加载中...（Router 功能待实现）"