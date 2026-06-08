import streamlit as st
from datetime import datetime, timedelta
from mock_data import LEADS, ACTIVITY, AGENT_RUNS, REVIEW_QUEUE, get_pipeline_summary, get_followup_due

# ── Page Config ────────────────────────────────────────────────────

st.set_page_config(
    page_title="Muawon AI Dashboard",
    page_icon="🤖",
    layout="wide",
)

# ── Sidebar Navigation ─────────────────────────────────────────────

st.sidebar.image("https://img.shields.io/badge/Muawon_AI-Live-brightgreen?style=for-the-badge", use_container_width=True)
st.sidebar.markdown("## Navigation")

page = st.sidebar.radio(
    "Go to",
    ["Pipeline Overview", "Lead Table", "Activity Feed", "Agent Status", "Human Review Queue"],
    label_visibility="collapsed"
)

st.sidebar.markdown("---")
st.sidebar.markdown("**System Status**")
st.sidebar.success("Orchestrator: Running")
st.sidebar.info(f"Last updated: {datetime.now().strftime('%H:%M:%S')}")
st.sidebar.markdown("---")
st.sidebar.caption("Muawon AI is Aintora's internal agentic AI system for B2B lead generation, outreach, and inbox management.")
st.sidebar.markdown("---")
st.sidebar.warning("All data shown is mock data. The underlying system is real and running in production.")
st.sidebar.markdown("---")
st.sidebar.markdown("**System Walkthrough**")
st.sidebar.video("https://youtu.be/25m-lOTb2Zk")

# ── Mock data banner ───────────────────────────────────────────────

st.info("All data shown in this dashboard is mock data for demonstration purposes. Muawon AI is a real production system running live at Aintora.")
st.markdown("### System Walkthrough")
st.video("https://youtu.be/25m-lOTb2Zk")
st.markdown("---")

# ── Status Colors ──────────────────────────────────────────────────

STATUS_COLORS = {
    "new": "🔵",
    "email_sent": "🟡",
    "followup_email_sent": "🟠",
    "response_received": "🟣",
    "qualified": "🟤",
    "closed_won": "🟢",
    "closed_lost": "🔴",
    "no_emails": "⚫",
}

AGENT_COLORS = {
    "search": "🔍",
    "outreach": "📧",
    "support": "💬",
    "orchestrator": "🎯",
}


# ══════════════════════════════════════════════════════════════════
# PAGE 1: Pipeline Overview
# ══════════════════════════════════════════════════════════════════

if page == "Pipeline Overview":
    st.title("Pipeline Overview")
    st.caption("Live summary of all leads across the Muawon AI sales pipeline.")

    summary = get_pipeline_summary()
    followup_due = get_followup_due()
    total = len(LEADS)
    won = summary.get("closed_won", 0)

    # ── Top metrics ────────────────────────────────────────────────
    st.markdown("### Key Metrics")
    col1, col2, col3, col4, col5 = st.columns(5)

    col1.metric("Total Leads", total)
    col2.metric("New (Uncontacted)", summary.get("new", 0))
    col3.metric("Follow-up Due", len(followup_due))
    col4.metric("Interested / Qualified", summary.get("response_received", 0) + summary.get("qualified", 0))
    col5.metric("Closed Won", won)

    st.markdown("---")

    # ── Pipeline funnel ────────────────────────────────────────────
    st.markdown("### Pipeline Breakdown")

    pipeline_stages = [
        ("🔵 New", summary.get("new", 0)),
        ("🟡 Email Sent", summary.get("email_sent", 0)),
        ("🟠 Follow-up Sent", summary.get("followup_email_sent", 0)),
        ("🟣 Response Received", summary.get("response_received", 0)),
        ("🟤 Qualified", summary.get("qualified", 0)),
        ("🟢 Closed Won", summary.get("closed_won", 0)),
        ("🔴 Closed Lost", summary.get("closed_lost", 0)),
        ("⚫ No Emails", summary.get("no_emails", 0)),
    ]

    cols = st.columns(len(pipeline_stages))
    for col, (label, count) in zip(cols, pipeline_stages):
        col.metric(label, count)

    st.markdown("---")

    # ── Follow-up due alert ────────────────────────────────────────
    if followup_due:
        st.markdown("### Leads Due for Follow-up")
        st.warning(f"{len(followup_due)} lead(s) were contacted more than 30 days ago and have not replied.")
        for lead in followup_due:
            days_ago = (datetime.now() - lead["last_updated"]).days
            st.markdown(f"- **{lead['company_name']}** ({lead['address']}) — emailed {days_ago} days ago")

    st.markdown("---")

    # ── Recent activity snapshot ───────────────────────────────────
    st.markdown("### Recent Activity")
    for entry in ACTIVITY[:5]:
        icon = AGENT_COLORS.get(entry["type"], "🤖")
        time_str = entry["timestamp"].strftime("%H:%M")
        st.markdown(f"{icon} `{time_str}` **{entry['agent']}** — {entry['action']}")


# ══════════════════════════════════════════════════════════════════
# PAGE 2: Lead Table
# ══════════════════════════════════════════════════════════════════

elif page == "Lead Table":
    st.title("Lead Table")
    st.caption("All leads discovered and tracked by the Search Agent.")

    # ── Filters ────────────────────────────────────────────────────
    col1, col2 = st.columns(2)

    with col1:
        status_filter = st.multiselect(
            "Filter by status",
            options=["new", "email_sent", "followup_email_sent", "response_received",
                     "qualified", "closed_won", "closed_lost", "no_emails"],
            default=[],
            placeholder="All statuses"
        )

    with col2:
        search_query = st.text_input("Search by company name or country", placeholder="e.g. Toronto")

    filtered = LEADS

    if status_filter:
        filtered = [l for l in filtered if l["status"] in status_filter]

    if search_query:
        q = search_query.lower()
        filtered = [
            l for l in filtered
            if q in l["company_name"].lower() or q in l["address"].lower()
        ]

    st.markdown(f"Showing **{len(filtered)}** of **{len(LEADS)}** leads")
    st.markdown("---")

    # ── Lead cards ─────────────────────────────────────────────────
    for lead in filtered:
        status_icon = STATUS_COLORS.get(lead["status"], "⚪")
        days_ago = (datetime.now() - lead["last_updated"]).days
        days_str = "today" if days_ago == 0 else f"{days_ago}d ago"

        with st.expander(f"{status_icon} {lead['company_name']} — {lead['address']} — {lead['status'].replace('_', ' ').title()} — {days_str}"):
            col1, col2 = st.columns(2)

            with col1:
                st.markdown(f"**Website:** {lead['website']}")
                st.markdown(f"**Emails:** {', '.join(lead['emails']) if lead['emails'] else 'None found'}")
                st.markdown(f"**Source Query:** {lead['source_query']}")

            with col2:
                st.markdown(f"**Description:** {lead['description']}")
                st.markdown(f"**AI Opportunity:** {lead['ai_opportunity']}")


# ══════════════════════════════════════════════════════════════════
# PAGE 3: Activity Feed
# ══════════════════════════════════════════════════════════════════

elif page == "Activity Feed":
    st.title("Activity Feed")
    st.caption("A timestamped log of every action taken by the Muawon AI agents.")

    agent_filter = st.multiselect(
        "Filter by agent",
        options=["Orchestrator", "Search Agent", "Outreach Agent", "Support Agent"],
        default=[],
        placeholder="All agents"
    )

    filtered_activity = ACTIVITY
    if agent_filter:
        filtered_activity = [a for a in ACTIVITY if a["agent"] in agent_filter]

    st.markdown("---")

    for entry in filtered_activity:
        icon = AGENT_COLORS.get(entry["type"], "🤖")
        time_str = entry["timestamp"].strftime("%Y-%m-%d %H:%M")

        col1, col2 = st.columns([1, 5])
        with col1:
            st.markdown(f"{icon} `{time_str}`")
        with col2:
            st.markdown(f"**{entry['agent']}** — {entry['action']}")
        st.markdown("---")


# ══════════════════════════════════════════════════════════════════
# PAGE 4: Agent Status
# ══════════════════════════════════════════════════════════════════

elif page == "Agent Status":
    st.title("Agent Status")
    st.caption("Current status and run statistics for all Muawon AI agents today.")

    for agent in AGENT_RUNS:
        status_badge = "🟢 Running" if agent["status"] == "running" else "🔵 Idle"
        time_str = agent["last_run"].strftime("%H:%M:%S")

        with st.container(border=True):
            col1, col2, col3 = st.columns([3, 1, 1])

            with col1:
                st.markdown(f"### {agent['agent']}")
                st.caption(agent["description"])

            with col2:
                st.markdown(f"**Status**")
                st.markdown(status_badge)

            with col3:
                st.markdown(f"**Runs Today**")
                st.markdown(f"**{agent['runs_today']}**")

            st.markdown(f"Last run: `{time_str}`")

    st.markdown("---")
    st.markdown("### How the Orchestrator Decides")
    st.markdown("""
The Orchestrator runs in an infinite ReAct loop, making decisions based on:

1. **Current time** — schedules search and outreach during active hours
2. **Database status** — checks how many new leads are waiting, whether follow-ups are due
3. **Email notifications** — wakes immediately from sleep when a new email arrives via Google Pub/Sub
4. **Session memory** — tracks which tools failed or hit rate limits today to avoid retrying them

Every decision is made autonomously. The only human touchpoint is the **Review Queue**, where draft replies wait for approval before being sent.
""")


# ══════════════════════════════════════════════════════════════════
# PAGE 5: Human Review Queue
# ══════════════════════════════════════════════════════════════════

elif page == "Human Review Queue":
    st.title("Human Review Queue")
    st.caption("Draft replies generated by the Support Agent, waiting for human approval before sending.")

    pending = [r for r in REVIEW_QUEUE if r["status"] == "pending"]
    approved = [r for r in REVIEW_QUEUE if r["status"] == "approved"]
    dismissed = [r for r in REVIEW_QUEUE if r["status"] == "dismissed"]

    col1, col2, col3 = st.columns(3)
    col1.metric("Pending Review", len(pending))
    col2.metric("Approved Today", len(approved))
    col3.metric("Dismissed Today", len(dismissed))

    st.markdown("---")

    if not pending:
        st.success("No replies pending review. All caught up.")
    else:
        st.info(f"{len(pending)} draft reply(s) waiting for your approval.")

    for item in REVIEW_QUEUE:
        status_icon = "🟡" if item["status"] == "pending" else ("🟢" if item["status"] == "approved" else "🔴")
        received_str = item["received_at"].strftime("%H:%M")

        with st.expander(f"{status_icon} {item['company']} — {item['subject']} — received {received_str}"):

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Original Email**")
                st.markdown(f"**From:** {item['from']}")
                st.markdown(f"**Category:** `{item['category']}`")
                st.text_area(
                    "Message",
                    value=item["original_message"],
                    height=150,
                    disabled=True,
                    key=f"original_{item['id']}"
                )

            with col2:
                st.markdown("**AI Draft Reply**")
                st.text_area(
                    "Draft",
                    value=item["draft_reply"],
                    height=150,
                    key=f"draft_{item['id']}"
                )

            if item["status"] == "pending":
                col_a, col_b, col_spacer = st.columns([1, 1, 4])
                with col_a:
                    if st.button("Approve and Send", key=f"approve_{item['id']}", type="primary"):
                        item["status"] = "approved"
                        st.success("Reply approved. Would be sent via Gmail API in production.")
                        st.rerun()
                with col_b:
                    if st.button("Dismiss", key=f"dismiss_{item['id']}"):
                        item["status"] = "dismissed"
                        st.warning("Reply dismissed.")
                        st.rerun()
            elif item["status"] == "approved":
                st.success("Approved and sent.")
            elif item["status"] == "dismissed":
                st.warning("Dismissed.")