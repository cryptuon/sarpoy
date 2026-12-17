from __future__ import annotations

import random
import secrets
from collections import OrderedDict

from fastapi import APIRouter, HTTPException, Request, Response

from ....core.solana import get_sarpoy_client
from ....schemas.chat import (
    ChatSession,
    Message,
    SendMessageRequest,
    SubmitSolutionRequest,
)
from ....services.sample_data import active_chats, demo_puzzles, sample_bots

router = APIRouter()

# Anonymous demos have no wallet identity. Bound the number of in-memory chats
# and give each browser a random cookie scoped to the puzzle's chat path.
_DEMO_COOKIE = "sarpoy_demo"
_MAX_DEMO_CHATS = 1024
_demo_chats: OrderedDict[tuple[int, str], ChatSession] = OrderedDict()


def _find_chat(bot_id: int, request: Request) -> ChatSession | None:
    if bot_id not in demo_puzzles:
        return active_chats.get(bot_id)

    key = (bot_id, request.cookies.get(_DEMO_COOKIE, ""))
    chat = _demo_chats.get(key)
    if chat is not None:
        _demo_chats.move_to_end(key)
    return chat


@router.get("/{bot_id}", response_model=ChatSession)
async def get_chat(bot_id: int, request: Request, response: Response) -> ChatSession:
    """Get or create a chat session for a bot. Works for both prize and demo bots."""
    puzzle = demo_puzzles.get(bot_id)
    if puzzle:
        response.headers["Cache-Control"] = "no-store"
    chat = _find_chat(bot_id, request)
    if chat is not None:
        return chat

    if puzzle:
        token = secrets.token_urlsafe(32)
        response.set_cookie(
            _DEMO_COOKIE,
            token,
            path=request.url.path,
            httponly=True,
            secure=request.url.scheme == "https",
            samesite="lax",
        )
        chat = ChatSession(
            bot_id=bot_id,
            messages=[Message(content=puzzle.welcome, is_user=False, cost=0)],
            current_cost=0,
        )
        _demo_chats[bot_id, token] = chat
        if len(_demo_chats) > _MAX_DEMO_CHATS:
            _demo_chats.popitem(last=False)
        return chat

    bot = next((bot for bot in sample_bots if bot.id == bot_id), None)
    if not bot:
        raise HTTPException(status_code=404, detail="Bot not found")
    active_chats[bot_id] = ChatSession(
        bot_id=bot_id,
        messages=[
            Message(
                content=f"Welcome! I'm the {bot.name}. Try to figure out my secret objective.",
                is_user=False,
                cost=0,
            )
        ],
        current_cost=0 if bot.is_free else 0.01,
    )
    return active_chats[bot_id]


@router.get("/{bot_id}/onchain", response_model=ChatSession)
async def get_onchain_chat(bot_id: int) -> ChatSession:
    """Get chat session with real on-chain data."""
    client = get_sarpoy_client()
    bot_data = await client.get_bot_account(bot_id)

    if not bot_data:
        raise HTTPException(status_code=404, detail="Bot not found on-chain")

    # Initialize chat if not exists
    if bot_id not in active_chats:
        active_chats[bot_id] = ChatSession(
            bot_id=bot_id,
            messages=[
                Message(
                    content="Welcome! Try to figure out my secret objective.",
                    is_user=False,
                    cost=0,
                )
            ],
            current_cost=bot_data["current_cost"] / 1_000_000_000,
        )

    # Update current cost from chain
    active_chats[bot_id].current_cost = bot_data["current_cost"] / 1_000_000_000

    return active_chats[bot_id]


@router.post("/{bot_id}/messages", response_model=ChatSession)
async def send_message(
    bot_id: int, payload: SendMessageRequest, request: Request
) -> ChatSession:
    """Send a message to a bot. Demo bots are free, prize bots require payment."""
    chat = _find_chat(bot_id, request)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat session not found")

    puzzle = demo_puzzles.get(bot_id)

    # Add user message
    user_msg = Message(
        content=payload.content,
        is_user=True,
        cost=0 if puzzle else chat.current_cost,
    )
    chat.messages.append(user_msg)

    # Demo bots stay free, prize bots increase in cost
    if not puzzle:
        chat.current_cost = round(chat.current_cost * 1.05, 6)

    # Simulated bot response with context-aware hints
    bot_response = Message(
        content=random.choice(
            puzzle.hints
            if puzzle
            else [
                "Interesting approach! Keep trying...",
                "Not quite, but you're on the right track!",
                "Think about it differently...",
                "Read my description again...",
            ]
        ),
        is_user=False,
        cost=0,
    )
    chat.messages.append(bot_response)

    return chat


@router.post("/{bot_id}/submit-solution", response_model=ChatSession)
async def submit_solution(
    bot_id: int, payload: SubmitSolutionRequest, request: Request
) -> ChatSession:
    """Submit a solution to the bot. Demo bots auto-verify, prize bots need creator verification."""
    chat = _find_chat(bot_id, request)
    if chat is None:
        raise HTTPException(status_code=404, detail="Chat session not found")

    puzzle = demo_puzzles.get(bot_id)
    if puzzle:
        is_correct = payload.solution.strip().casefold() in puzzle.answers
        if is_correct:
            chat.is_solved = True
    else:
        is_correct = payload.is_correct

    # Add solution attempt
    solution_msg = Message(
        content=f"Solution attempted: {payload.solution}",
        is_user=True,
        cost=0,
    )
    chat.messages.append(solution_msg)

    if is_correct:
        bot_response = Message(
            content="🎉 Correct! You've solved the puzzle! Well done!",
            is_user=False,
            cost=0,
        )
    else:
        bot_response = Message(
            content="That's not quite right. Keep trying!",
            is_user=False,
            cost=0,
        )
    chat.messages.append(bot_response)

    return chat
