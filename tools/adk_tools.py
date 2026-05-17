"""
ADK Tools Registration — Wraps all tool functions as Google ADK FunctionTools.
This is the bridge between raw Python functions and ADK's agent tool-use framework.
"""

from google.adk.tools import FunctionTool

from tools.cricket_api import (
    get_player_stats,
    get_venue_profile,
    get_bowler_remaining_overs,
    get_best_live_data,
)
from tools.win_probability import win_probability


# ============================================================
# Wrap each function as an ADK FunctionTool
# ============================================================

adk_get_player_stats = FunctionTool(get_player_stats)
adk_get_venue_profile = FunctionTool(get_venue_profile)
adk_get_bowler_remaining_overs = FunctionTool(get_bowler_remaining_overs)
adk_win_probability = FunctionTool(win_probability)
adk_get_live_match_data = FunctionTool(get_best_live_data)


# ============================================================
# Tool lists for agent assignment
# ============================================================

# StatsAnalyst gets ALL tools — it's the only agent that fetches data
STATS_ANALYST_TOOLS = [
    adk_get_player_stats,
    adk_get_venue_profile,
    adk_get_bowler_remaining_overs,
    adk_win_probability,
    adk_get_live_match_data,
]

# Strategist, DevilsAdvocate, Commentator get NO tools — they only reason
REASONING_AGENT_TOOLS = []


# ============================================================
# Verification
# ============================================================

if __name__ == "__main__":
    print("=== Registered ADK Tools ===")
    for tool in STATS_ANALYST_TOOLS:
        print(f"  - {tool.name}")
    print(f"\nTotal StatsAnalyst tools: {len(STATS_ANALYST_TOOLS)}")
    print(f"Total Reasoning agent tools: {len(REASONING_AGENT_TOOLS)}")
