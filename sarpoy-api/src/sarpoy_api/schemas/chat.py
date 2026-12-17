from __future__ import annotations

from pydantic import Field

from .base import CamelModel


class Message(CamelModel):
    content: str
    is_user: bool
    cost: float


class ChatSession(CamelModel):
    bot_id: int
    messages: list[Message]
    is_solved: bool = False
    current_cost: float = Field(default=0.01)


class SendMessageRequest(CamelModel):
    """Request to send a message to a bot."""
    content: str
    transaction_signature: str | None = None


class SubmitSolutionRequest(CamelModel):
    """Request to submit a solution (creator only)."""
    solution: str
    solver_address: str
    is_correct: bool
