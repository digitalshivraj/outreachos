"""
OutreachOS — connection check.

Run this FIRST, before anything else:

    uv run python verify_setup.py scout

If this prints "Connected as: ..." your Band credentials and WebSocket
URL are correct. If a single agent cannot connect here, nothing
downstream will work — fix this before building further.
"""

import asyncio
import logging
import os
import sys

from dotenv import load_dotenv
from band import Agent
from band.adapters import AnthropicAdapter
from band.config import load_agent_config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("verify")

MODEL = "claude-sonnet-4-6"


async def verify(role: str) -> None:
    load_dotenv()
    agent_id, api_key = load_agent_config(role)
    logger.info("Loaded %s: %s", role, agent_id)

    adapter = AnthropicAdapter(model=MODEL)
    agent = Agent.create(
        adapter=adapter,
        agent_id=agent_id,
        api_key=api_key,
    )

    await agent.start()
    logger.info("Connected as: %s", getattr(agent, "agent_name", agent_id))
    logger.info("Setup verified successfully.")
    await agent.stop()


if __name__ == "__main__":
    role = sys.argv[1].lower() if len(sys.argv) > 1 else "scout"
    asyncio.run(verify(role))
