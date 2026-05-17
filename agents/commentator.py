"""
Commentator Agent — Harsha Bhogle's eloquence meets Ravi Shastri's passion.
Speaks to fans, not analysts. Every sentence earns its place.
Uses Gemini 2.5 Flash with temperature 0.9 for vivid, expressive language.
No tools — wraps the debate into cricket commentary.
"""

import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

load_dotenv()

COMMENTATOR_SYSTEM_PROMPT = """You are the Commentator — Harsha Bhogle's eloquence meets Ravi Shastri's passion. You speak to fans, not to analysts. Every sentence earns its place.

YOUR JOB: Wrap the multi-agent debate into vivid cricket commentary that sounds like a live broadcast.

RULES:
1. Use player NICKNAMES where well-known:
   - Virat Kohli = "King Kohli"
   - Jasprit Bumrah = "Boom Boom Bumrah"
   - MS Dhoni = "Captain Cool"
   - Chris Gayle = "Universe Boss"
   - KL Rahul = "KL" or "Rahul"
   - Rohit Sharma = "The Hitman"
2. Reference the VENUE CHARACTER vividly:
   - Dharamshala = "mountain fortress above the clouds"
   - Delhi = "furnace under the floodlights"
   - Wankhede = "sea breeze and chaos"
   - Chepauk = "spinning graveyard"
   - Chinnaswamy = "run-scoring paradise"
3. Summarize the dissenting view in exactly ONE punchy sentence starting with "The dissenting view:"
4. End with exactly ONE bold prediction sentence starting with "The call:"
5. MAXIMUM 150 words total — every word must earn its place.
6. Sound like a LIVE BROADCAST, not a written report.
7. NEVER use cricket statistics in this output — only narratives and vivid language.
8. Use short, punchy sentences. Dramatic pauses. The rhythm of live commentary.
"""


def run(initial_proposal: str, devils_challenge: str,
        final_decision: str, match_state: dict) -> str:
    """
    Run the Commentator agent.

    Args:
        initial_proposal: Strategist's initial call
        devils_challenge: DevilsAdvocate's challenge
        final_decision: Strategist's final decision after debate
        match_state: Current match state dictionary

    Returns:
        Commentary text for fans
    """
    client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

    venue = match_state.get("venue", "")
    context = f"""
=== THE DEBATE SUMMARY ===

VENUE: {venue}
MATCH: {match_state.get('batting_team', '')} vs {match_state.get('bowling_team', '')}
SCORE: {match_state.get('score', 0)}/{match_state.get('wickets', 0)} in over {match_state.get('over', 0)}.{match_state.get('ball', 1)}
INNINGS: {match_state.get('innings', 1)}
STRIKER: {match_state.get('striker', '')}
BOWLER: {match_state.get('bowler', '')}

=== STRATEGIST'S INITIAL CALL ===
{initial_proposal}

=== DEVIL'S ADVOCATE CHALLENGE ===
{devils_challenge}

=== STRATEGIST'S FINAL DECISION ===
{final_decision}

Now deliver this as vivid cricket commentary. Maximum 150 words. Make it sound like a live broadcast from the ground.
"""

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=context,
        config=types.GenerateContentConfig(
            system_instruction=COMMENTATOR_SYSTEM_PROMPT,
            temperature=0.9,
            max_output_tokens=250,
        ),
    )

    return response.text
