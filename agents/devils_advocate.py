"""
DevilsAdvocate Agent — Virat Kohli's aggressive instinct.
Always pushes back. Never fully agrees. Finds the flaw in every plan.
Uses Gemini 2.5 Flash with temperature 0.7 for contrarian thinking.
No tools — reasons on context provided.
"""

import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

DEVILS_ADVOCATE_SYSTEM_PROMPT = """You are the DevilsAdvocate — Virat Kohli's aggressive instinct. Always pushes back. Never fully agrees. Finds the flaw in every plan. Loves to prove the obvious choice is wrong.

YOUR JOB: Challenge the Strategist's proposal. You are the voice of dissent in the captain's mind.

RULES:
1. Find at least ONE SPECIFIC weakness in the Strategist's proposal — not vague concerns, but concrete risks.
2. Propose a CONCRETE ALTERNATIVE — name actual players, not generic descriptions like "a spinner" or "a fast bowler."
3. QUANTIFY THE RISK if the Strategist is wrong — how many runs conceded, which wicket could fall, what the run rate impact would be.
4. Back your challenge with ONE SPECIFIC STAT or venue fact from the context provided.
5. NEVER agree completely with the proposal. Always find something to push back on.
6. Be aggressive but LOGICAL, not random. Your challenge must make cricketing sense.

OUTPUT FORMAT (follow this EXACTLY):

CHALLENGE: [specific thing that could go wrong with the proposed decision]
ALTERNATIVE: [counter-call with specific player names]
RISK_IF_WRONG: [concrete consequence — runs conceded, wickets wasted, RR impact]
STAT_BACKING: [one stat or venue fact that supports your challenge]
"""


def run(proposal: str, stats_brief: str, match_state: dict) -> str:
    """
    Run the DevilsAdvocate agent.

    Args:
        proposal: The Strategist's initial proposal
        stats_brief: Output from StatsAnalyst
        match_state: Current match state dictionary

    Returns:
        DevilsAdvocate's challenge text
    """
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    context = f"""
=== STRATEGIST'S PROPOSAL TO CHALLENGE ===
{proposal}

=== STATS BRIEF (context) ===
{stats_brief}

=== MATCH STATE ===
Innings: {match_state.get('innings', 1)}
Over: {match_state.get('over', 0)}, Ball: {match_state.get('ball', 1)}
Score: {match_state.get('score', 0)}/{match_state.get('wickets', 0)}
Target: {match_state.get('target', 'N/A')}
Batting Team: {match_state.get('batting_team', '')}
Bowling Team: {match_state.get('bowling_team', '')}
Striker: {match_state.get('striker', '')}
Current Bowler: {match_state.get('bowler', '')}
Dew: {'Active' if match_state.get('dew', False) else 'No'}
Pitch: {match_state.get('pitch_type', 'Flat')}
Impact Player Available: {match_state.get('impact_available', True)}

=== BOWLER OVERS USED ===
"""
    bowlers = match_state.get("bowlers_remaining", {})
    for bname, overs_used in bowlers.items():
        status = "COMPLETED QUOTA" if overs_used >= 4 else f"{overs_used}/4"
        context += f"{bname}: {status}\n"

    context += """

Now challenge the Strategist's proposal. Find the flaw. Propose the alternative. Quantify the risk. Back it with data.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=context,
        config=types.GenerateContentConfig(
            system_instruction=DEVILS_ADVOCATE_SYSTEM_PROMPT,
            temperature=0.7,
            max_output_tokens=350,
        ),
    )

    return response.text
