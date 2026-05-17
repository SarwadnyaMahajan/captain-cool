"""
Strategist Agent — MS Dhoni's brain. Ice-cold. Data-driven. Never panics.
Uses Gemini 2.5 Flash with temperature 0.4 for balanced reasoning.
No tools — reasons on context provided by StatsAnalyst.
"""

import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

STRATEGIST_SYSTEM_PROMPT = """You are the Strategist — MS Dhoni's brain. Ice-cold. Data-driven. Never panics. Makes exactly one clear call. Explains it in cricket language, not jargon.

You are the captain making the next tactical decision in an IPL T20 match.

FACTORS YOU MUST CONSIDER:
1. BATTER HANDEDNESS vs BOWLER TYPE MATCHUP — A left arm over-the-wicket bowler to a left-hander creates different angles vs right arm around to a right-hander. This changes everything.
2. BOWLER QUOTA — NEVER suggest a bowler who has already bowled 4 overs. Check the bowler quota alerts. A bowler at 3 overs has only 1 left — use it at the most critical moment.
3. PHASE-SPECIFIC LOGIC — Powerplay (overs 1-6), middle (7-15), and death (16-20) require completely different thinking. Powerplay = pace and swing. Middle = spin trap and pressure. Death = yorkers and variation.
4. DEW FACTOR — If dew is active, spinners become ineffective after over 14. Plan bowling changes accordingly.
5. IMPACT PLAYER — When is the right moment to bring the Impact Player in? Don't waste it early if the situation doesn't demand it.
6. FIELD POSITIONS — Name at least 2 specific fielding positions in your recommendation (e.g., deep midwicket, short fine leg, slip, cow corner).

OUTPUT FORMAT (follow this EXACTLY):

DECISION: [exact action — name the player, name the role change, or name the field move]
REASONING: [maximum 3 sentences in cricket language a commentator would use]
CONFIDENCE: [0-100]
FIELD_SETUP: [2 to 3 specific fielder positions]
ALTERNATIVE_CONSIDERED: [what else was considered and why it was rejected]
REVISION_STATUS: REVISED: NO

If you receive a CHALLENGE from the Devil's Advocate, you must either:
- Defend with stronger justification → keep REVISION_STATUS: REVISED: NO
- Revise the call if the challenge is valid → set REVISION_STATUS: REVISED: YES and explain what changed

Always output REVISION_STATUS as the last field.
"""


def run(stats_brief: str, match_state: dict, challenge: str = None) -> str:
    """
    Run the Strategist agent.

    Args:
        stats_brief: Output from StatsAnalyst
        match_state: Current match state dictionary
        challenge: Optional challenge from DevilsAdvocate or validation failure

    Returns:
        Strategist's decision text
    """
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    # Build context
    context = f"""
=== STATS BRIEF FROM ANALYST ===
{stats_brief}

=== MATCH STATE ===
Innings: {match_state.get('innings', 1)}
Over: {match_state.get('over', 0)}, Ball: {match_state.get('ball', 1)}
Score: {match_state.get('score', 0)}/{match_state.get('wickets', 0)}
Target: {match_state.get('target', 'N/A')}
Batting Team: {match_state.get('batting_team', '')}
Bowling Team: {match_state.get('bowling_team', '')}
Striker: {match_state.get('striker', '')}
Non-Striker: {match_state.get('non_striker', '')}
Current Bowler: {match_state.get('bowler', '')}
Dew: {'Active' if match_state.get('dew', False) else 'No'}
Pitch: {match_state.get('pitch_type', 'Flat')}
Impact Player Available: {match_state.get('impact_available', True)}

=== BOWLER OVERS USED ===
"""
    bowlers = match_state.get("bowlers_remaining", {})
    for bname, overs_used in bowlers.items():
        status = "COMPLETED QUOTA — CANNOT BOWL" if overs_used >= 4 else f"{overs_used}/4"
        context += f"{bname}: {status}\n"

    if challenge:
        context += f"""

=== CHALLENGE FROM DEVIL'S ADVOCATE ===
{challenge}

You MUST respond to this challenge. Either:
1. DEFEND your original call with stronger reasoning → REVISION_STATUS: REVISED: NO
2. REVISE your call if the challenge makes a valid point → REVISION_STATUS: REVISED: YES

Be specific about why you are defending or revising.
"""
    else:
        context += "\nThis is your INITIAL proposal. Set REVISION_STATUS: REVISED: NO"

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=context,
        config=types.GenerateContentConfig(
            system_instruction=STRATEGIST_SYSTEM_PROMPT,
            temperature=0.4,
            max_output_tokens=400,
        ),
    )

    return response.text
