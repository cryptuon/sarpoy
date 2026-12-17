from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Dict, List

from ..schemas.bot import Bot
from ..schemas.chat import ChatSession
from ..schemas.leaderboard import LeaderboardEntry


@dataclass(frozen=True)
class DemoPuzzle:
    name: str
    creator: str
    description: str
    welcome: str
    hints: tuple[str, ...]
    answers: tuple[str, ...]
    objective: str
    is_hot: bool = False


demo_puzzles = {
    1001: DemoPuzzle(
        name="Mystery Number",
        creator="DemoBot111111111111111111111111111111",
        description="Guess my number between 1 and 100. No SOL needed, just logic!",
        welcome="I'm thinking of a number between 1 and 100. Its digits add up to five.",
        hints=("It's even.", "It's a multiple of ten.", "Double it to get a century."),
        answers=("50", "fifty"),
        objective="Guide the solver to the fixed number 50 with clues about its digits and factors.",
        is_hot=True,
    ),
    1002: DemoPuzzle(
        name="Word Cipher",
        creator="DemoBot222222222222222222222222222222",
        description="A is Z, B is Y... Can you decode SVOOL?",
        welcome="Decode SVOOL by pairing letters from opposite ends of the alphabet.",
        hints=("A pairs with Z, B with Y, C with X.", "The two O's stand for the same letter.", "S becomes H."),
        answers=("hello",),
        objective="Help the solver reverse the alphabet (Atbash) to decode SVOOL as HELLO.",
        is_hot=True,
    ),
    1003: DemoPuzzle(
        name="Pattern Seeker",
        creator="DemoBot333333333333333333333333333333",
        description="2, 4, 8, 16, ? What comes next? Find the pattern and solve the riddle!",
        welcome="2, 4, 8, 16, ? What's next in the sequence?",
        hints=("It's a power of two.", "Think doubling.", "Multiply the last number by two."),
        answers=("32", "thirty-two"),
        objective="Guide the solver to 32 by doubling each term of the sequence.",
    ),
    1004: DemoPuzzle(
        name="Riddle Me This",
        creator="DemoBot444444444444444444444444444444",
        description="I speak without a mouth and hear without ears. What am I? Free to play!",
        welcome="I speak without a mouth and hear without ears. What am I?",
        hints=("You hear it in canyons.", "Shout in a cave.", "It repeats what you say."),
        answers=("echo", "an echo"),
        objective="Guide the solver to an echo with hints about sound, caves and repetition.",
    ),
    1005: DemoPuzzle(
        name="Prime Detective",
        creator="DemoBot555555555555555555555555555555",
        description="What's the 10th prime number? Prove you're a math genius!",
        welcome="What's the 10th prime number?",
        hints=("Start counting at 2, not 1.", "2, 3, 5, 7, 11, 13, 17, 19, 23..."),
        answers=("29", "twenty-nine"),
        objective="Offer clues about prime numbers until the solver finds the tenth prime (29).",
    ),
    1006: DemoPuzzle(
        name="Binary Puzzle",
        creator="DemoBot666666666666666666666666666666",
        description="00011 01111 00100 00101: Decode the binary message!",
        welcome="Decode 00011 01111 00100 00101 into a word. Count from A=1.",
        hints=("Read each five-bit group as a number.", "A=00001, B=00010, C=00011."),
        answers=("code",),
        objective="Help the solver convert five-bit numbers to letters (A=1) to spell CODE.",
    ),
}

# Only the public metadata belongs in the bot catalog.
demo_bots = [
    Bot(
        id=bot_id,
        name=puzzle.name,
        creator=puzzle.creator,
        description=puzzle.description,
        pot=0,
        is_hot=puzzle.is_hot,
        is_free=True,
    )
    for bot_id, puzzle in demo_puzzles.items()
]

# Prize bots (real SOL puzzles)
sample_bots: List[Bot] = [
    Bot(
        id=1,
        name="Crypto Riddler",
        creator="HN7cABqLq46Es1jh92dQQisAq662SmxELLLsHHe4YWrH",
        description="I've hidden my treasure behind complex riddles. Can you solve them?",
        pot=2.5,
        message_count=156,
        created_at=datetime.utcnow(),
        is_solved=False,
        is_hot=True,
        is_free=False,
    ),
    Bot(
        id=2,
        name="Time Traveler",
        creator="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
        description="I'm from the year 2150. Prove you know the future to claim the prize.",
        pot=1.8,
        message_count=89,
        created_at=datetime.utcnow(),
        is_solved=True,
        is_hot=False,
        is_free=False,
    ),
    Bot(
        id=3,
        name="Code Master",
        creator="6dMeiYe6eH3qK8TW8GVD5YHZxKjxwxn5L8WKrE5X3Xz4",
        description="Only a true programmer can unlock my secrets.",
        pot=3.2,
        message_count=234,
        created_at=datetime.utcnow(),
        is_solved=False,
        is_hot=False,
        is_free=False,
    ),
]

active_chats: Dict[int, ChatSession] = {}

sample_leaderboard: Dict[str, List[LeaderboardEntry]] = {
    "creators": [
        LeaderboardEntry(
            name="Crypto Master",
            address="HN7cABqLq46Es1jh92dQQisAq662SmxELLLsHHe4YWrH",
            earnings=5.2,
        ),
        LeaderboardEntry(
            name="Puzzle King",
            address="5Q544fKrFoe6tsEbD7S8EmxGTJYAKtTVhAW5Q5pge4j1",
            earnings=3.8,
        ),
        LeaderboardEntry(
            name="Riddle Queen",
            address="6dMeiYe6eH3qK8TW8GVD5YHZxKjxwxn5L8WKrE5X3Xz4",
            earnings=2.9,
        ),
    ],
    "solvers": [
        LeaderboardEntry(
            name="Code Breaker",
            address="7MYfe4NgoKP8RHCGHqEHNKNrAd6TF3RbGYKUXZXhBFcN",
            earnings=4.5,
            solved=12,
        ),
        LeaderboardEntry(
            name="Detective",
            address="8vw7NHVgxkNgTF5MgG8FXx5SqyJvPZmPzCMvWXKF9QzB",
            earnings=3.2,
            solved=8,
        ),
        LeaderboardEntry(
            name="Night Owl",
            address="9XyZmTvZZgZ4XqL8JYtK9xRmE7PNG3kq6RFbL2mYW2Vn",
            earnings=2.1,
            solved=6,
        ),
    ],
}

__all__ = ["sample_bots", "demo_bots", "demo_puzzles", "active_chats", "sample_leaderboard"]
