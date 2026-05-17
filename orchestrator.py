"""
Orchestrator — Manages the full 5-turn agent debate loop.
Runs StatsAnalyst → Strategist → DevilsAdvocate → Strategist → Commentator
with validation checks between turns.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(__file__))

from agents import stats_analyst, strategist, devils_advocate, commentator


# ============================================================
# VALIDATION FUNCTION
# ============================================================

def validate_decision(response: str, match_state: dict) -> tuple:
    """
    Validate the Strategist's decision against match constraints.

    Checks:
    1. If a bowler at 4 overs is mentioned in the response, reject.
    2. If 'impact player' is mentioned but impact_available is False, reject.

    Args:
        response: The Strategist's response text
        match_state: Current match state dictionary

    Returns:
        Tuple of (is_valid: bool, message: str)
    """
    response_lower = response.lower()

    # Check 1: Bowler quota violation
    bowlers_remaining = match_state.get("bowlers_remaining", {})
    for bowler_name, overs_used in bowlers_remaining.items():
        if overs_used >= 4 and bowler_name.lower() in response_lower:
            return (
                False,
                f"VALIDATION FAILED: {bowler_name} has already bowled 4 overs "
                f"and CANNOT bowl again. Please choose a different bowler. "
                f"Available bowlers: {[b for b, o in bowlers_remaining.items() if o < 4]}"
            )

    # Check 2: Impact player availability
    if "impact player" in response_lower and not match_state.get("impact_available", True):
        return (
            False,
            "VALIDATION FAILED: Impact Player is NOT available for this match. "
            "Please revise your decision without relying on the Impact Player."
        )

    return (True, "")


# ============================================================
# MAIN ORCHESTRATOR FUNCTION
# ============================================================

def run_captain_cool(match_state: dict) -> dict:
    """
    Run the full 5-turn Captain Cool agent debate.

    Turn 1: StatsAnalyst — fetches data, produces stats brief
    Turn 2: Strategist — initial proposal (with validation)
    Turn 3: DevilsAdvocate — challenges the proposal
    Turn 4: Strategist — responds to challenge (with validation)
    Turn 5: Commentator — wraps debate in commentary

    Args:
        match_state: Dictionary with all match parameters

    Returns:
        Dictionary with all 5 agent outputs plus metadata
    """
    results = {}

    # ──────────────────────────────────────────────
    # TURN 1 — StatsAnalyst
    # ──────────────────────────────────────────────
    print("[Orchestrator] TURN 1 — StatsAnalyst fetching data...")
    stats_brief, live_data = stats_analyst.run(match_state)
    results["stats_brief"] = stats_brief
    results["live_data"] = live_data
    print("[Orchestrator] StatsAnalyst complete")

    # ──────────────────────────────────────────────
    # TURN 2 — Strategist initial proposal
    # ──────────────────────────────────────────────
    print("[Orchestrator] TURN 2 — Strategist making the call...")
    initial_proposal = strategist.run(stats_brief, match_state)

    # Validation check
    is_valid, validation_msg = validate_decision(initial_proposal, match_state)
    if not is_valid:
        print(f"[Orchestrator] Validation failed: {validation_msg}")
        print("[Orchestrator] Re-running Strategist with constraint...")
        initial_proposal = strategist.run(stats_brief, match_state, challenge=validation_msg)

    results["initial_proposal"] = initial_proposal
    print("[Orchestrator] Strategist proposal complete")

    # ──────────────────────────────────────────────
    # TURN 3 — DevilsAdvocate
    # ──────────────────────────────────────────────
    print("[Orchestrator] TURN 3 — DevilsAdvocate pushing back...")
    devils_challenge = devils_advocate.run(initial_proposal, stats_brief, match_state)
    results["devils_challenge"] = devils_challenge
    print("[Orchestrator] DevilsAdvocate challenge complete")

    # ──────────────────────────────────────────────
    # TURN 4 — Strategist responds to challenge
    # ──────────────────────────────────────────────
    print("[Orchestrator] TURN 4 — Strategist responding to challenge...")
    final_decision = strategist.run(stats_brief, match_state, challenge=devils_challenge)

    # Validation check again
    is_valid, validation_msg = validate_decision(final_decision, match_state)
    if not is_valid:
        print(f"[Orchestrator] Final decision validation failed: {validation_msg}")
        final_decision += f"\n\n[SYSTEM NOTE: {validation_msg}]"

    results["final_decision"] = final_decision

    # Parse REVISION_STATUS
    decision_revised = "REVISION_STATUS: REVISED: YES" in final_decision
    results["decision_revised"] = decision_revised
    print(f"[Orchestrator] Strategist final decision complete (revised: {decision_revised})")

    # ──────────────────────────────────────────────
    # TURN 5 — Commentator
    # ──────────────────────────────────────────────
    print("[Orchestrator] TURN 5 — Commentator taking the mic...")
    commentary = commentator.run(
        initial_proposal, devils_challenge, final_decision, match_state
    )
    results["commentary"] = commentary
    print("[Orchestrator] Commentator complete")

    print("[Orchestrator] === All 5 turns complete ===")
    return results
