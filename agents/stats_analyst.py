"""
StatsAnalyst Agent — Fetches live data and produces a structured stats brief.
Uses Gemini 2.5 Flash with temperature 0.1 for maximum factual accuracy.
This is the ONLY agent with ADK tools registered.
"""

import os
import json
from google import genai
from google.genai import types
from dotenv import load_dotenv

import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from tools.cricket_api import get_player_stats, get_venue_profile, get_best_live_data
from tools.win_probability import win_probability

load_dotenv()

STATS_ANALYST_SYSTEM_PROMPT = """You are StatsAnalyst — a cricket data specialist for IPL T20 matches.

YOUR ONLY JOB: Process match state data and return a structured stats brief. You are NOT a strategist. You do NOT make decisions. You report facts.

RULES:
1. You must ALWAYS report the data source (live API or hardcoded fallback) and timestamp.
2. If live data is available, use the live score and overs to override manually entered values.
3. Report batter handedness EVERY TIME — it changes field setup completely.
4. Flag any bowler who has bowled 3 or more overs with a BOWLER_QUOTA_ALERT.
5. Give win probability as a SINGLE NUMBER, not a range.
6. NEVER guess any number — only report what the tool results show.
7. Determine the match phase: powerplay (overs 1-6), middle (overs 7-15), death (overs 16-20).

OUTPUT FORMAT (follow this EXACTLY):

LIVE_DATA_SOURCE: [cricapi.com live or hardcoded fallback]
FETCHED_AT: [timestamp or N/A]
MATCH_PHASE: [powerplay or middle or death]
BATTING_WIN_PROB: [X]%
PROJECTED_OR_REQUIRED: [projected score for 1st innings OR required RR for 2nd innings]
KEY_BATTER: [name] ([handedness]-handed) — [one line of 2026 stats]
KEY_BOWLER_THREAT: [name] — [why dangerous today]
VENUE_FACTOR: [one critical venue insight]
BOWLER_QUOTA_ALERT: [name at 3 or 4 overs, or NONE]
CONFIDENCE: [high or medium or low] — [one sentence reason]
"""


def run(match_state: dict) -> tuple:
    """
    Run the StatsAnalyst agent.

    Args:
        match_state: Dictionary with current match parameters including
                     batting_team, bowling_team, striker, bowler, venue,
                     innings, over, ball, score, wickets, target, etc.

    Returns:
        Tuple of (stats_brief_text, live_data_dict)
    """
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # STEP 1: Fetch live data
    batting_team = match_state.get("batting_team", "")
    # Use batting team keyword for live data search
    live_data = get_best_live_data(batting_team)

    # STEP 2: Get player stats
    striker_name = match_state.get("striker", "")
    bowler_name = match_state.get("bowler", "")
    striker_stats = get_player_stats(striker_name)
    bowler_stats = get_player_stats(bowler_name)

    # STEP 3: Get venue profile
    venue = match_state.get("venue", "")
    venue_profile = get_venue_profile(venue)

    # STEP 4: Calculate win probability
    innings = match_state.get("innings", 1)
    over = match_state.get("over", 0)
    ball = match_state.get("ball", 1)
    score = match_state.get("score", 0)
    wickets = match_state.get("wickets", 0)
    target = match_state.get("target", 0)
    balls_bowled = match_state.get("balls_bowled", (over * 6) + ball)

    wp_result = win_probability(
        score=score,
        wickets=wickets,
        balls_bowled=balls_bowled,
        target=target,
        innings=innings,
    )

    # STEP 5: Check bowler quotas
    bowler_alerts = []
    bowlers_remaining = match_state.get("bowlers_remaining", {})
    for bname, overs_used in bowlers_remaining.items():
        if overs_used >= 3:
            bowler_alerts.append(f"{bname}: {overs_used}/4 overs used")

    # STEP 6: Build context for Gemini
    context = f"""
=== LIVE DATA ===
Data Source: {live_data.get('data_source', 'unknown')}
Fetched At: {live_data.get('fetched_at', 'N/A')}
Match Status: {live_data.get('match_status', 'unknown')}
Live Score: {live_data.get('current_score', 'N/A')}
Live Over: {live_data.get('current_over', 'N/A')}
Live Run Rate: {live_data.get('run_rate', 'N/A')}

=== MATCH STATE (from user input) ===
Innings: {innings}
Over: {over}, Ball: {ball}
Balls Bowled: {balls_bowled}
Score: {score}/{wickets}
Target: {target if innings == 2 else 'N/A (1st innings)'}
Batting Team: {match_state.get('batting_team', '')}
Bowling Team: {match_state.get('bowling_team', '')}
Dew Factor: {'Active' if match_state.get('dew', False) else 'No dew'}
Pitch Type: {match_state.get('pitch_type', 'Flat')}
Impact Player Available: {match_state.get('impact_available', True)}

=== STRIKER STATS ===
{json.dumps(striker_stats, indent=2)}

=== BOWLER STATS ===
{json.dumps(bowler_stats, indent=2)}

=== VENUE PROFILE ===
{json.dumps(venue_profile, indent=2)}

=== WIN PROBABILITY CALCULATION ===
{json.dumps(wp_result, indent=2)}

=== BOWLER QUOTA ALERTS ===
{'; '.join(bowler_alerts) if bowler_alerts else 'No alerts — all bowlers within quota'}
"""

    # STEP 7: Send to Gemini
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=context,
        config=types.GenerateContentConfig(
            system_instruction=STATS_ANALYST_SYSTEM_PROMPT,
            temperature=0.1,
            max_output_tokens=500,
        ),
    )

    stats_brief = response.text

    return (stats_brief, live_data)
