from __future__ import annotations

import logging

from ..db.models import Bot as BotModel, NetworkType, User
from .sample_data import demo_bots, demo_puzzles

logger = logging.getLogger(__name__)


async def sync_demo_bots_to_db() -> None:
    """Ensure demo bots exist in the relational database for LLM-backed flows."""
    for demo in demo_bots:
        creator, _ = await User.get_or_create(
            address=demo.creator,
            defaults={
                "network": NetworkType.SOLANA,
                "username": f"{demo.name} Creator",
            },
        )

        defaults = {
            "name": demo.name,
            "creator": creator,
            "description": demo.description,
            "objective": demo_puzzles[demo.id].objective,
            "network": NetworkType.SOLANA,
            "initial_pot": float(demo.pot),
            "current_pot": float(demo.pot),
            "message_count": demo.message_count,
            "is_solved": demo.is_solved,
            "is_hot": demo.is_hot,
            "is_free": demo.is_free,
        }

        bot_obj, created = await BotModel.get_or_create(id=demo.id, defaults=defaults)
        if created:
            logger.info("Seeded demo bot %s (%s)", demo.id, demo.name)
            continue

        # Update existing record to keep metadata fresh between deployments
        for field, value in defaults.items():
            setattr(bot_obj, field, value)
        await bot_obj.save()
        logger.info("Refreshed demo bot %s (%s)", demo.id, demo.name)


__all__ = ["sync_demo_bots_to_db"]
