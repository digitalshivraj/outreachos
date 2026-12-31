# OutreachOS

An open-source, multi-agent cold-outreach engine built on [Band](https://band.ai).
Three specialized AI agents collaborate in a shared Band room to research a
prospect, write personalized cold-email variants, and gate them through a
compliance reviewer that can **reject work and send it back** — so nothing
ships that would damage sender reputation or break email law.

Built for the Band of Agents Hackathon (June 2026).

**Live demo:** [step through a real run](https://outreachos-e9mgyjq68ymhz3ubddqxtz.streamlit.app/).
It replays the run described below. The demo sits on free hosting, so press the
wake-up button if it is asleep.

## What makes it different

Most "AI email generators" are a single linear prompt chain: input goes in,
copy comes out. OutreachOS is **non-linear**. The Compliance agent holds veto
power — if any draft fails a CAN-SPAM, spam-trigger, or honesty check, the work
goes *back* to the Copywriter with specific required fixes, and the loop repeats
until the batch passes. That review-and-reject loop is the core feature, and
it mirrors the hardest real-world problem in outbound: bad email destroys sender
reputation faster than good email builds pipeline.

Every handoff is a message in a Band room, so the coordination is fully visible
and auditable — not hidden inside function calls.

## Architecture

```mermaid
flowchart TD
    H["Human: company, persona, product"] -->|mention| S["Scout: research and pick angle"]
    S -->|brief| C["Copywriter: 3 email variants"]
    C -->|review| R["Compliance: CAN-SPAM, spam, honesty"]
    R -->|REJECTED with fixes| C
    R -->|APPROVED| F["Human final approval, report, log"]
```

All coordination happens **through Band**. Each agent runs as its own process,
connects over WebSocket, and only sees messages that @mention it. The Band
Anthropic adapter handles message routing and the tool loop automatically —
the entire multi-agent behavior, including the veto loop, lives in the three
system prompts in `prompts.py`.

## A real run (Notion, Head of Sales)

A live run that demonstrates the veto loop:

1. **Scout** researches Notion's enterprise scale-up, picks a pain-based angle
   (deals going dark as the sales org scales), and hands a brief to Copywriter.
2. **Copywriter** writes three variants (short / medium / long) and submits
   them to Compliance.
3. **Compliance** passes two variants but **rejects** the long one — it caught
   an unverifiable performance stat ("20–30% more at-risk deals") presented as
   fact, an honesty violation. It returns the specific fix required.
4. **Copywriter** rewrites the flagged variant into an attributed, qualified
   claim and resubmits all three.
5. **Compliance** approves, posts the final packet with a per-variant compliance
   report and a reasoning log, and ends the run.

The rejection is the point: a single-pass generator would have shipped the
unverifiable stat.

## Setup

Requires Python 3.10+ and [uv](https://docs.astral.sh/uv/).

1. Create three **Remote Agents** on [app.band.ai](https://app.band.ai)
   (`Scout`, `Copywriter`, `Compliance`). Copy each agent's UUID, API key,
   and handle.
2. Install dependencies:
   ```
   uv venv --python 3.11
   uv pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and add your Anthropic API key.
4. Copy `agent_config.yaml.example` to `agent_config.yaml` and paste each
   agent's UUID and API key.
5. In `prompts.py`, set `SCOUT` / `COPYWRITER` / `COMPLIANCE` to the exact
   Band handles of your agents (Band routes strictly by full @mention).

## Run

Verify one connection first:
```
uv run python verify_setup.py scout
```
If it prints `Connected as: Scout`, your credentials and the Band connection
are good.

Then run all three agents, one per terminal:
```
uv run python run_agent.py scout
uv run python run_agent.py copywriter
uv run python run_agent.py compliance
```

In the Band web UI, create a room, add all three agents as participants, and
kick off a run by @mentioning Scout:
```
@<your-namespace>/scout research Notion, target persona Head of Sales,
product is our outbound analytics platform that flags at-risk deals.
```
Watch the agents hand off through the room, and watch Compliance reject and
loop work back when a draft trips a check.

## Design note: the human-approval step

Band's programmatic Human API (posting to a room *as* a human from code)
requires an enterprise plan. On the free / Pro tier, the human kicks off the
run and gives final approval **directly in the Band web UI**. This keeps the
whole multi-agent exchange visible in one place, which is also the clearest
way to demonstrate the system.

## Roadmap (not yet implemented)

These are deliberately out of scope for the hackathon build and are honest
next steps, not current features:

- **Live web research for Scout** via Tavily — currently Scout reasons from the
  model's own knowledge, which is why the Compliance honesty check matters.
  Wiring a real search tool would ground its facts.
- **Streamlit control panel** — a thin UI to launch runs and display the final
  packet outside the Band web UI.
- **Configurable compliance rulesets** per jurisdiction (GDPR/PECR alongside
  CAN-SPAM).

## Work with me

I build outreach and lead systems like this one for businesses: cold email
pipelines with a compliance check before anything is sent, lead qualification,
WhatsApp follow-up, and the reporting around them.

If your outreach is hurting your sender reputation, or your team is buried in
leads that never answer, write to me at
[chincholkar.shivraj1@gmail.com](mailto:chincholkar.shivraj1@gmail.com). More of
my work is on my [GitHub profile](https://github.com/digitalshivraj).

## License

MIT — see [LICENSE](LICENSE).
