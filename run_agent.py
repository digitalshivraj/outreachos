"""
OutreachOS — agent launcher.

Run ONE agent per process. Open three terminals:

    uv run python run_agent.py scout
    uv run python run_agent.py copywriter
    uv run python run_agent.py compliance

Each connects to Band over WebSocket and waits to be @mentioned in any
room it has been added to. The adapter handles message routing, the
send-message tool loop, and reconnection automatically.
"""

import asyncio
import logging
import os
import sys

from dotenv import load_dotenv
from band import Agent
from band.adapters import AnthropicAdapter
from band.config import load_agent_config

from prompts import PROMPTS

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("outreachos")

# Use the current Sonnet model string from console.anthropic.com.
# Verify the exact string in your Anthropic console before running.
MODEL = "claude-sonnet-4-6"


async def main(role: str) -> None:
    if role not in PROMPTS:
        raise SystemExit(f"Unknown role '{role}'. Choose: {', '.join(PROMPTS)}")

    load_dotenv()

    # agent_config.yaml must have a block keyed by the role name (scout, etc.)
    agent_id, api_key = load_agent_config(role)
    logger.info("Loaded %s agent: %s", role, agent_id)

    adapter = AnthropicAdapter(
        model=MODEL,
        system_prompt=PROMPTS[role],
        # Shows tool calls/handoffs as events in the room — great for the
        # demo video, since judges can see the coordination happening live.
        enable_execution_reporting=True,
        max_tokens=4096,
    )

    agent = Agent.create(
        adapter=adapter,
        agent_id=agent_id,
        api_key=api_key,
    )

    logger.info("%s is running. Press Ctrl+C to stop.", role.capitalize())
    await agent.run()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        raise SystemExit("Usage: uv run python run_agent.py <scout|copywriter|compliance>")
    asyncio.run(main(sys.argv[1].lower()))
