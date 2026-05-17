"""
Captain Cool — IPL AI Strategist
Streamlit UI with match presets, 5-tab results, live data banner, and debate log.
"""

import streamlit as st
import json
import sys
import os

sys.path.insert(0, os.path.dirname(__file__))

from orchestrator import run_captain_cool

# ============================================================
# PAGE CONFIG
# ============================================================

st.set_page_config(
    page_title="Captain Cool — IPL AI Strategist",
    page_icon="🏏",
    layout="wide",
)

# ============================================================
# CUSTOM CSS
# ============================================================

st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 1rem 0;
    }
    .commentary-text {
        font-size: 1.3rem;
        font-style: italic;
        line-height: 1.8;
        text-align: center;
        padding: 2rem;
        color: #E8E8E8;
    }
    .badge-revised {
        background: #28a745;
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
    }
    .badge-defended {
        background: #007bff;
        color: white;
        padding: 0.4rem 1rem;
        border-radius: 20px;
        font-weight: bold;
        display: inline-block;
    }
    .footer {
        text-align: center;
        padding: 2rem 0;
        color: #888;
        font-size: 0.85rem;
    }
</style>
""", unsafe_allow_html=True)

# ============================================================
# HEADER
# ============================================================

st.markdown("# 🏏 Captain Cool — IPL AI Strategist")
st.markdown("*Multi-agent debate system powered by Google Gemini 2.5 Flash & Google ADK*")
st.divider()

# ============================================================
# SIDEBAR — Quick Load Presets
# ============================================================

st.sidebar.header("⚡ Quick Load Today's Match")

preset = st.sidebar.selectbox(
    "Select match preset",
    [
        "Custom",
        "PBKS vs RCB — Match 61 — Dharamshala 3:30 PM",
        "DC vs RR — Match 62 — Delhi 7:30 PM",
    ],
    key="preset_selector",
)

# Define preset values
if preset == "PBKS vs RCB — Match 61 — Dharamshala 3:30 PM":
    defaults = {
        "innings": 1, "over": 8, "ball": 1,
        "score": 72, "wickets": 1, "target": 0,
        "batting_team": "Royal Challengers Bengaluru",
        "bowling_team": "Punjab Kings",
        "striker": "Virat Kohli",
        "non_striker": "Jacob Bethell",
        "bowler": "Arshdeep Singh",
        "venue": "HPCA Stadium Dharamshala",
        "dew": False, "impact_available": True,
        "pitch_type": "Flat",
        "bowler_names": ["Arshdeep Singh", "Lockie Ferguson", "Harpreet Brar", "Azmatullah Omarzai", "Marco Jansen"],
        "bowler_overs": [1, 1, 0, 0, 0],
    }
elif preset == "DC vs RR — Match 62 — Delhi 7:30 PM":
    defaults = {
        "innings": 2, "over": 8, "ball": 1,
        "score": 80, "wickets": 2, "target": 185,
        "batting_team": "Delhi Capitals",
        "bowling_team": "Rajasthan Royals",
        "striker": "KL Rahul",
        "non_striker": "Axar Patel",
        "bowler": "Jofra Archer",
        "venue": "Arun Jaitley Stadium Delhi",
        "dew": True, "impact_available": True,
        "pitch_type": "Flat",
        "bowler_names": ["Jofra Archer", "Ravindra Jadeja", "Ravi Bishnoi", "Nandre Burger", "Sandeep Sharma"],
        "bowler_overs": [2, 1, 1, 1, 0],
    }
else:
    defaults = {
        "innings": 1, "over": 0, "ball": 1,
        "score": 0, "wickets": 0, "target": 0,
        "batting_team": "", "bowling_team": "",
        "striker": "", "non_striker": "", "bowler": "",
        "venue": "",
        "dew": False, "impact_available": True,
        "pitch_type": "Flat",
        "bowler_names": ["", "", "", "", ""],
        "bowler_overs": [0, 0, 0, 0, 0],
    }

# ============================================================
# MAIN FORM — Two columns
# ============================================================

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("📊 Match State")
    innings = st.selectbox("Innings", [1, 2], index=defaults["innings"] - 1)
    over = st.slider("Over (completed)", 0, 19, defaults["over"])
    ball = st.slider("Ball in current over", 1, 6, defaults["ball"])
    score = st.number_input("Score", min_value=0, max_value=500, value=defaults["score"])
    wickets = st.slider("Wickets fallen", 0, 9, defaults["wickets"])
    target = st.number_input("Target — 2nd innings only, set 0 for 1st innings", min_value=0, max_value=500, value=defaults["target"])

with col_right:
    st.subheader("👥 Teams & Players")
    batting_team = st.text_input("Batting Team", value=defaults["batting_team"])
    bowling_team = st.text_input("Bowling Team", value=defaults["bowling_team"])
    striker = st.text_input("Striker Name", value=defaults["striker"])
    non_striker = st.text_input("Non-Striker Name", value=defaults["non_striker"])
    bowler = st.text_input("Current Bowler Name", value=defaults["bowler"])
    venue = st.text_input("Venue", value=defaults["venue"])

# ============================================================
# CONDITIONS ROW
# ============================================================

st.subheader("🌤️ Match Conditions")
cond_col1, cond_col2, cond_col3 = st.columns(3)

with cond_col1:
    dew = st.checkbox("Dew factor active", value=defaults["dew"])
with cond_col2:
    impact_available = st.checkbox("Impact Player available", value=defaults["impact_available"])
with cond_col3:
    pitch_type = st.selectbox("Pitch type", ["Flat", "Turning", "Two-paced", "Pace-friendly"],
                              index=["Flat", "Turning", "Two-paced", "Pace-friendly"].index(defaults["pitch_type"]))

# ============================================================
# BOWLER OVERS SECTION
# ============================================================

st.subheader("🎯 Bowler Overs Used This Innings")

bowler_cols = st.columns(5)
bowler_names_input = []
bowler_overs_input = []

for i in range(5):
    with bowler_cols[i]:
        bname = st.text_input(f"Bowler {i+1}", value=defaults["bowler_names"][i], key=f"bowler_name_{i}")
        bovers = st.number_input(f"Overs", min_value=0, max_value=4, value=defaults["bowler_overs"][i], key=f"bowler_overs_{i}")
        bowler_names_input.append(bname)
        bowler_overs_input.append(bovers)

# ============================================================
# SUBMIT BUTTON
# ============================================================

st.divider()

# Calculate balls_bowled
balls_bowled = (over * 6) + ball

if st.button("🏏 Get Captain's Call", type="primary", use_container_width=True):

    # Build match state
    bowlers_remaining = {}
    for i in range(5):
        if bowler_names_input[i].strip():
            bowlers_remaining[bowler_names_input[i].strip()] = bowler_overs_input[i]

    match_state = {
        "innings": innings,
        "over": over,
        "ball": ball,
        "balls_bowled": balls_bowled,
        "score": score,
        "wickets": wickets,
        "target": target if innings == 2 else 0,
        "batting_team": batting_team,
        "bowling_team": bowling_team,
        "striker": striker,
        "non_striker": non_striker,
        "bowler": bowler,
        "venue": venue,
        "dew": dew,
        "impact_available": impact_available,
        "pitch_type": pitch_type,
        "bowlers_remaining": bowlers_remaining,
    }

    # Progress bar
    progress = st.progress(0, text="Initializing...")

    try:
        # We run the full orchestrator but show progress manually
        progress.progress(10, text="🔍 StatsAnalyst fetching live data...")

        from agents import stats_analyst as sa_module
        stats_brief, live_data = sa_module.run(match_state)
        progress.progress(25, text="✅ StatsAnalyst complete")

        progress.progress(35, text="🧠 Strategist making the call...")
        from agents import strategist as st_module
        initial_proposal = st_module.run(stats_brief, match_state)

        # Validate
        from orchestrator import validate_decision
        is_valid, val_msg = validate_decision(initial_proposal, match_state)
        if not is_valid:
            initial_proposal = st_module.run(stats_brief, match_state, challenge=val_msg)

        progress.progress(50, text="✅ Strategist proposal complete")

        progress.progress(60, text="😈 DevilsAdvocate pushing back...")
        from agents import devils_advocate as da_module
        devils_challenge = da_module.run(initial_proposal, stats_brief, match_state)
        progress.progress(75, text="✅ DevilsAdvocate challenge complete")

        progress.progress(80, text="🧠 Strategist responding to challenge...")
        final_decision = st_module.run(stats_brief, match_state, challenge=devils_challenge)

        # Validate again
        is_valid, val_msg = validate_decision(final_decision, match_state)
        if not is_valid:
            final_decision += f"\n\n[SYSTEM NOTE: {val_msg}]"

        decision_revised = "REVISION_STATUS: REVISED: YES" in final_decision
        progress.progress(90, text="✅ Strategist final decision complete")

        progress.progress(95, text="🎙️ Commentator taking the mic...")
        from agents import commentator as cm_module
        commentary = cm_module.run(initial_proposal, devils_challenge, final_decision, match_state)
        progress.progress(100, text="✅ All agents complete!")

        results = {
            "stats_brief": stats_brief,
            "live_data": live_data,
            "initial_proposal": initial_proposal,
            "devils_challenge": devils_challenge,
            "final_decision": final_decision,
            "commentary": commentary,
            "decision_revised": decision_revised,
        }

    except Exception as e:
        st.error(f"Error running agents: {str(e)}")
        st.exception(e)
        st.stop()

    # ============================================================
    # LIVE DATA BANNER
    # ============================================================

    st.divider()

    data_source = live_data.get("data_source", "unknown")

    if data_source == "cricapi.com live":
        st.success(
            f"🟢 **Live data fetched from CricAPI** — "
            f"{live_data.get('batting_team', '')} vs {live_data.get('bowling_team', '')} — "
            f"{live_data.get('current_score', 'N/A')} — "
            f"Over {live_data.get('current_over', 'N/A')} — "
            f"Fetched at {live_data.get('fetched_at', 'N/A')}"
        )
    elif data_source == "cricbuzz scrape":
        st.success(
            f"🟠 **Live data scraped from Cricbuzz** — "
            f"{live_data.get('batting_team', '')} vs {live_data.get('bowling_team', '')} — "
            f"{live_data.get('current_score', 'N/A')} — "
            f"Over {live_data.get('current_over', 'N/A')} — "
            f"Fetched at {live_data.get('fetched_at', 'N/A')}"
        )
    elif data_source == "espncricinfo scrape":
        st.info(
            f"🔵 **Data scraped from ESPNCricinfo** — "
            f"{live_data.get('current_score', 'N/A')} — "
            f"Fetched at {live_data.get('fetched_at', 'N/A')}"
        )
    else:
        st.warning(
            "🟡 **All live sources unavailable** — using pre-loaded match data — manual inputs are active"
        )

    # ============================================================
    # RESULT TABS
    # ============================================================

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📊 Stats Brief",
        "🧠 Initial Proposal",
        "😈 Devil's Advocate",
        "✅ Final Decision",
        "🎙️ Commentary",
    ])

    with tab1:
        st.subheader("Stats Brief — StatsAnalyst")
        # Show data source info prominently
        st.caption(f"**LIVE_DATA_SOURCE:** {data_source}")
        st.caption(f"**FETCHED_AT:** {live_data.get('fetched_at', 'N/A')}")
        st.info(results["stats_brief"])

    with tab2:
        st.subheader("Strategist — Initial Call")
        st.success(results["initial_proposal"])

    with tab3:
        st.subheader("DevilsAdvocate — The Challenge")
        st.warning(results["devils_challenge"])

    with tab4:
        st.subheader("Strategist — Final Call")
        st.success(results["final_decision"])

        # Revision badge
        if results["decision_revised"]:
            st.markdown(
                '<span class="badge-revised">✅ Strategist revised the call after the debate</span>',
                unsafe_allow_html=True,
            )
        else:
            st.markdown(
                '<span class="badge-defended">🛡️ Strategist defended the original call</span>',
                unsafe_allow_html=True,
            )

    with tab5:
        st.subheader("🎙️ Live Commentary")
        st.markdown(
            f'<div class="commentary-text">{results["commentary"]}</div>',
            unsafe_allow_html=True,
        )

    # ============================================================
    # DEBATE LOG — For judges
    # ============================================================

    with st.expander("📜 Full Agent Debate Log — For Evaluation", expanded=False):
        st.markdown("### 🔧 Tool Call Log")
        st.markdown(f"**Data Source:** {data_source}")
        st.markdown(f"**Fetched At:** {live_data.get('fetched_at', 'N/A')}")
        st.markdown("**Raw Live Data:**")
        st.code(json.dumps(live_data, indent=2, default=str), language="json")

        st.divider()

        st.markdown("### TURN 1 — StatsAnalyst")
        st.code(results["stats_brief"], language="text")

        st.divider()

        st.markdown("### TURN 2 — Strategist Initial Proposal")
        st.code(results["initial_proposal"], language="text")

        st.divider()

        st.markdown("### TURN 3 — DevilsAdvocate Challenge")
        st.code(results["devils_challenge"], language="text")

        st.divider()

        st.markdown("### TURN 4 — Strategist Final Decision")
        st.code(results["final_decision"], language="text")

        st.divider()

        st.markdown("### TURN 5 — Commentator")
        st.code(results["commentary"], language="text")

# ============================================================
# FOOTER
# ============================================================

st.divider()
st.markdown(
    '<div class="footer">Built with Google Gemini 2.5 Flash · Google ADK · GDG Cloud Pune APL 2026</div>',
    unsafe_allow_html=True,
)
