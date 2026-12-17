from __future__ import annotations

from collections import OrderedDict

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from sarpoy_api.api.api_v1.routes import bots, chats
from sarpoy_api.services.sample_data import demo_puzzles


@pytest.fixture
def app(monkeypatch: pytest.MonkeyPatch) -> FastAPI:
    monkeypatch.setattr(chats, "_demo_chats", OrderedDict())
    app = FastAPI()
    app.include_router(bots.router, prefix="/api/v1/bots")
    app.include_router(chats.router, prefix="/api/v1/chats")
    return app


@pytest.mark.parametrize(
    ("bot_id", "answer"),
    [
        (key, answer)
        for key, puzzle in demo_puzzles.items()
        for answer in puzzle.answers
    ],
)
def test_demo_solution_is_local_to_chat(app: FastAPI, bot_id: int, answer: str) -> None:
    player, other = TestClient(app), TestClient(app)
    catalog = "/api/v1/bots/demo"
    path = f"/api/v1/chats/{bot_id}"
    puzzle = demo_puzzles[bot_id]
    before = other.get(catalog).json()
    assert {bot["id"] for bot in before} == set(demo_puzzles) == set(range(1001, 1007))
    assert all(definition.answers for definition in demo_puzzles.values())
    assert all(not bot["isSolved"] and bot["isFree"] for bot in before)
    assert all("answers" not in bot and "objective" not in bot for bot in before)

    initial = other.get(path).json()
    assert player.get(path).json() == initial
    assert not initial["isSolved"]
    assert initial["messages"][0]["content"] == puzzle.welcome
    hint = player.post(f"{path}/messages", json={"content": "Hint?"}).json()
    assert hint["messages"][-1]["content"] in puzzle.hints
    assert hint["currentCost"] == 0

    response = player.post(
        f"{path}/submit-solution",
        json={
            "solution": f" {answer.upper()} ",
            "solverAddress": "demo",
            "isCorrect": False,
        },
    )
    assert response.status_code == 200, response.text
    assert response.json()["isSolved"]
    assert player.get(path).json() == response.json()
    assert other.get(path).json() == initial
    assert other.get(catalog).json() == before


def test_demo_rejects_incorrect_answer_even_if_marked_correct(app: FastAPI) -> None:
    player = TestClient(app)
    path = "/api/v1/chats/1006"
    attempt = {"solution": "10011", "solverAddress": "demo", "isCorrect": True}
    assert player.post(f"{path}/submit-solution", json=attempt).status_code == 404
    player.get(path)
    response = player.post(f"{path}/submit-solution", json=attempt)
    assert response.status_code == 200, response.text
    assert not response.json()["isSolved"]
    assert not player.get(path).json()["isSolved"]


def test_demo_clues_encode_the_answers() -> None:
    cipher = demo_puzzles[1002]
    binary = demo_puzzles[1006]
    word = "".join(chr(ord("Z") - (ord(c) - ord("A"))) for c in "HELLO")
    bits = " ".join(f"{ord(c) - ord('A') + 1:05b}" for c in "CODE")
    for puzzle, clue, answer in [(cipher, word, "hello"), (binary, bits, "code")]:
        assert clue in puzzle.description and clue in puzzle.welcome
        assert answer in puzzle.answers
        assert answer in puzzle.objective.lower()


def test_demo_chats_are_scoped_to_puzzle_and_evict_least_recently_used(
    app: FastAPI, monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.setattr(chats, "_MAX_DEMO_CHATS", 2)
    player = TestClient(app)
    first = "/api/v1/chats/1001"
    second = "/api/v1/chats/1002"
    player.get(first)
    player.get(second)
    hint = {"content": "Hint?"}
    active = player.post(f"{first}/messages", json=hint)
    assert active.status_code == 200
    assert player.get("/api/v1/chats/1003").status_code == 200
    assert player.post(f"{second}/messages", json=hint).status_code == 404
    assert player.get(first).json() == active.json()
    assert not player.get(second).json()["isSolved"]
