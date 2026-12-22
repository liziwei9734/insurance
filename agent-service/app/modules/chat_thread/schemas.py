from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, Field, field_validator


class ChatThreadRequest(BaseModel):
    title: str = Field(default="新会话", max_length=200, min_length=1)

    @field_validator("title", mode="before")
    @classmethod
    def normalize_title(cls, value: str) -> str:
        return value.strip()


class ChatThreadResponse(BaseModel):
    """会话响应"""
    id: UUID  # 会话ID, 也是LangGraph的thread_id
    title: str  # 会话标题
    created_at: datetime  # 创建时间
    updated_at: datetime  # 更新时间
