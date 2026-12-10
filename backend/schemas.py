"""HTTP request schemas and validation limits."""

from typing import Literal

from pydantic import BaseModel, Field

from backend.config import settings


class ChatMessage(BaseModel):
    role: Literal["user", "assistant"]
    content: str = Field(min_length=1)


class ChatRequest(BaseModel):
    question: str = Field(min_length=1)
    history: list[ChatMessage] = Field(
        default_factory=list, max_length=settings.max_history_messages
    )
    conversation_id: str | None = Field(default=None, max_length=100)
