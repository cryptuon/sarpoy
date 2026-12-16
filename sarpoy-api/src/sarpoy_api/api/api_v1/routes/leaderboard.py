from fastapi import APIRouter, HTTPException, Query

from ....schemas.leaderboard import LeaderboardEntry, RecentSolve
from ....services.sample_data import sample_leaderboard, sample_bots

router = APIRouter()


# Register this literal path before /{board_type} so it is not treated as a board.
@router.get("/recent-solves", response_model=list[RecentSolve])
async def get_recent_solves(limit: int = Query(10, le=50)) -> list[RecentSolve]:
    """Get recent puzzle solves."""
    # Get solved bots from sample_bots
    solved_bots = [bot for bot in sample_bots if bot.is_solved]

    # Map to RecentSolve format (using creator as solver for demo)
    recent_solves = []
    for i, bot in enumerate(solved_bots[:limit]):
        recent_solves.append(RecentSolve(
            id=bot.id,
            bot_name=bot.name,
            solver=bot.creator,
            prize=bot.pot,
            time_ago=f"{i + 1} hour{'s' if i > 0 else ''} ago"
        ))

    return recent_solves


@router.get("/{board_type}", response_model=list[LeaderboardEntry])
async def get_leaderboard(
    board_type: str,
    period: str = Query("all", regex="^(day|week|month|all)$"),
) -> list[LeaderboardEntry]:
    if board_type not in sample_leaderboard:
        raise HTTPException(status_code=400, detail="Invalid board type")

    # Period filtering will rely on persisted stats once Tortoise models land.
    return sample_leaderboard[board_type]
