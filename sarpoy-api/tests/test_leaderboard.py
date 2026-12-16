from __future__ import annotations

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from sarpoy_api.api.api_v1.routes.leaderboard import router


@pytest.fixture
def client() -> TestClient:
    app = FastAPI()
    app.include_router(router, prefix="/api/v1/leaderboard")
    return TestClient(app)


def test_recent_solves(client: TestClient) -> None:
    response = client.get("/api/v1/leaderboard/recent-solves", params={"limit": 5})
    assert response.status_code == 200, response.text
    solves = response.json()
    assert isinstance(solves, list)
    assert 0 < len(solves) <= 5
    assert "botName" in solves[0]


@pytest.mark.parametrize("board", ["solvers", "creators"])
def test_leaderboard(client: TestClient, board: str) -> None:
    response = client.get(f"/api/v1/leaderboard/{board}")
    assert response.status_code == 200, response.text
    entries = response.json()
    assert isinstance(entries, list)
    assert "address" in entries[0]


def test_unknown_board(client: TestClient) -> None:
    response = client.get("/api/v1/leaderboard/unknown")
    assert response.status_code == 400
    assert response.json()["detail"] == "Invalid board type"
