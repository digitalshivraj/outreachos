# OutreachOS

An open-source multi-agent cold-outreach engine built on [Band](https://band.ai).
Three specialized AI agents collaborate in a Band room to research a prospect,
write personalized cold-email variants, and gate them through a compliance
reviewer that can **reject work and send it back** — so nothing ships that
would damage sender reputation.

Built for the Band of Agents Hackathon (June 2026).

## What makes it different

Most "AI email generators" are a single linear prompt chain. OutreachOS is
non-linear: the **Compliance agent holds veto power**. If any draft fails a
CAN-SPAM or spam-trigger check, it goes *back* to the Copywriter with specific
fixes, and the loop repeats until the batch passes. That review-and-reject
loop is the core feature and the hardest real-world problem in outbound.

## Architecture

```
Human (Band room)
      │  brief: company + persona + product
      ▼
   Scout  ──@mention──▶  Copywriter  ──@mention──▶  Compliance
 research + angle        3 variants                CAN-SPAM + spam check
                              ▲                          │
                              └──── REJECTED: fixes ──────┘   (veto loop)
                                                         │ APPROVED
                                                         ▼
                                              Human final approval
                                              + compliance report + log
```

All coordination happens **through Band**: each handoff is an @mention in the
shared room, and the Anthropic adapter routes messages automatically. Agents
only see messages that mention them.

## Setup

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/).

1. Create three **Remote Agents** on [app.band.ai](https://app.band.ai):
   `Scout`, `Copywriter`, `Compliance`. Copy each agent's UUID and API key.
2. Install:
   ```
   uv init
   uv add "band-sdk[anthropic]" python-dotenv streamlit tavily-python
   ```
3. Copy `.env.example` to `.env` and fill in your Anthropic key.
4. Copy `agent_config.yaml.example` to `agent_config.yaml` and paste the three
   agents' UUIDs and keys.
5. Open `prompts.py` and set `SCOUT` / `COPYWRITER` / `COMPLIANCE` to the exact
   @handles of the agents you created (Band routes by @mention).

## Run

Verify one connection first — this is the make-or-break check:
```
uv run python verify_setup.py scout
```

Then run all three agents, one per terminal:
```
uv run python run_agent.py scout
uv run python run_agent.py copywriter
uv run python run_agent.py compliance
```

In the Band web UI, create a room, add all three agents as participants, and
kick off a run:
```
@Scout research Acme Corp, target persona VP of Sales, product is our
outbound analytics platform.
```
Watch the agents hand off, and watch Compliance reject and loop back when a
draft trips a check.

## A note on the human-approval step

The programmatic Human API (posting to a room as a human from code) requires
a Band enterprise plan. On the free / Pro tier, the human kicks off the run
and gives final approval **directly in the Band web UI**. This is also the
clearest thing to show in a demo — the multi-agent room is visible and live.
A Streamlit control panel (`app.py`) is included as optional polish.

## License

MIT — see [LICENSE](LICENSE).
