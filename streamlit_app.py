"""
OutreachOS — interactive demo (Streamlit).

This app walks through a real OutreachOS run: the three agents coordinating
through a Band room, the compliance veto loop rejecting a flawed draft, and the
final approved packet. It presents the actual output of the system (the agents
run locally against Band via the Python SDK; this hosted view replays a real
run so judges can step through it).
"""
import streamlit as st

st.set_page_config(page_title="OutreachOS", page_icon="📨", layout="centered")

TEAL = "#3FD0C9"
CORAL = "#E2574C"
GREEN = "#4ADE80"

st.markdown(
    f"""
    <div style="padding:8px 0 0 0">
      <h1 style="margin-bottom:0">OutreachOS</h1>
      <p style="color:{TEAL};font-size:1.15rem;margin-top:4px">
        Compliance-gated multi-agent outreach on Band
      </p>
      <p style="color:#6b7280">
        Three AI agents — Scout, Copywriter, Compliance — collaborate in a Band
        room to research a prospect, write cold-email variants, and gate them
        through a compliance reviewer that can reject and rewrite bad copy
        before anything ships.
      </p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.info(
    "This hosted view steps through a **real run** of the system. The agents run "
    "locally against Band via the Python SDK; here you can walk through that run "
    "and see the compliance veto loop in action. Code: github.com/digitalshivraj/outreachos",
    icon="ℹ️",
)

st.divider()

# --- Inputs (pre-filled with the real run) ---
st.subheader("1 · The brief")
col1, col2 = st.columns(2)
with col1:
    company = st.text_input("Company", "Notion")
    persona = st.text_input("Target persona", "Head of Sales")
with col2:
    product = st.text_area(
        "Product / service",
        "Outbound analytics platform that flags at-risk deals",
        height=80,
    )

run = st.button("▶  Run the workflow", type="primary", use_container_width=True)

if run or st.session_state.get("ran"):
    st.session_state["ran"] = True

    st.divider()
    st.subheader("2 · The agents coordinate through Band")

    # Scout
    with st.chat_message("assistant", avatar="🔍"):
        st.markdown("**Scout** → @Copywriter")
        st.markdown(
            "Researched the target. **Angle: pain-based** — a PLG→enterprise "
            "scale-up is where deals go dark: new reps, longer cycles, more "
            "stakeholders. Handing the brief to Copywriter."
        )

    # Copywriter
    with st.chat_message("assistant", avatar="✍️"):
        st.markdown("**Copywriter** → @Compliance")
        st.markdown("Three variants drafted (short / medium / long). Submitting for review.")
        with st.expander("View the three variants"):
            st.markdown(
                "**V1 (short)** — Subject: *Notion's pipeline is growing — are the blind spots too?*\n\n"
                "**V2 (medium)** — Subject: *When a deal goes dark at Notion, how fast do you find out?*\n\n"
                "**V3 (long)** — Subject: *Scaling Notion's sales org fast — where pipeline visibility breaks down* "
                "— *contains: \"Sales leaders typically catch 20–30% more at-risk deals in month one.\"*"
            )

    # Compliance — REJECT
    with st.chat_message("assistant", avatar="🛡️"):
        st.markdown(f"<span style='color:{CORAL};font-weight:700'>Compliance: REJECTED</span> → @Copywriter", unsafe_allow_html=True)
        st.markdown(
            "V1 and V2 pass. **V3 fails the honesty check**: the line *\"20–30% "
            "more at-risk deals\"* is an unverifiable statistic presented as fact. "
            "Required fix: remove it, attribute it, or soften to an anecdote. "
            "**Nothing ships until V3 is corrected.**"
        )

    st.markdown(
        f"<div style='text-align:center;color:{CORAL};font-weight:700;padding:6px'>"
        "↑ the veto loop — work goes back, not forward</div>",
        unsafe_allow_html=True,
    )

    # Copywriter — resubmit
    with st.chat_message("assistant", avatar="✍️"):
        st.markdown("**Copywriter** → @Compliance")
        st.markdown(
            "Fixed V3 — replaced the invented stat with an attributed, qualified "
            "statement. Resubmitting all three."
        )

    # Compliance — APPROVE
    with st.chat_message("assistant", avatar="🛡️"):
        st.markdown(f"<span style='color:{GREEN};font-weight:700'>Compliance: APPROVED</span> → human", unsafe_allow_html=True)
        st.markdown("All three variants clear CAN-SPAM, spam-trigger, and honesty checks. Final packet ready.")
        with st.expander("View the compliance report"):
            st.markdown(
                "| Check | V1 | V2 | V3 |\n"
                "|---|---|---|---|\n"
                "| CAN-SPAM opt-out present | ✅ | ✅ | ✅ |\n"
                "| Subject line honest | ✅ | ✅ | ✅ |\n"
                "| No spam-trigger language | ✅ | ✅ | ✅ |\n"
                "| No fabricated stats | ✅ | ✅ | ✅ |\n\n"
                "*Reasoning log: Round 1 rejected on V3's unverifiable stat; "
                "Round 2 corrected to an attributed claim; all three now clear.*"
            )

    st.divider()
    st.subheader("3 · Why it matters")
    st.markdown(
        f"A single-pass AI email generator would have **shipped the invented "
        f"statistic**. The <span style='color:{TEAL};font-weight:700'>compliance "
        f"veto loop</span> — agents reviewing each other's output and sending work "
        f"backward — is the differentiator, and it runs entirely through Band.",
        unsafe_allow_html=True,
    )

st.divider()
st.caption("Open-source · MIT · built on Band · github.com/digitalshivraj/outreachos")
