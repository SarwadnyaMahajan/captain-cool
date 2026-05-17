"""
Win Probability Tool — DLS-based projection and chase probability calculator.
Uses a simplified DLS resource table to project scores and calculate win probability.
"""

# DLS Resource Table
# Maps wickets lost (0-9) to a list of 20 resource percentage values.
# Index 0 = start of over 1 (0 overs completed), Index 19 = start of over 20 (19 overs completed).
# Values represent % of batting resources remaining at the START of each over.

DLS_RESOURCE_TABLE = {
    0: [100.0, 96.1, 92.2, 88.3, 84.4, 80.5, 76.6,
        72.7, 68.8, 64.9, 61.0, 57.1, 53.2, 49.3,
        45.4, 41.5, 37.6, 33.7, 29.8, 25.9],

    1: [93.4, 89.7, 86.1, 82.5, 78.9, 75.3, 71.7,
        68.1, 64.5, 60.9, 57.3, 53.7, 50.1, 46.5,
        42.9, 39.3, 35.7, 32.1, 28.5, 24.9],

    2: [85.1, 81.8, 78.5, 75.2, 71.9, 68.6, 65.3,
        62.0, 58.7, 55.4, 52.1, 48.8, 45.5, 42.2,
        38.9, 35.6, 32.3, 29.0, 25.7, 22.4],

    3: [74.9, 72.0, 69.1, 66.2, 63.3, 60.4, 57.5,
        54.6, 51.7, 48.8, 45.9, 43.0, 40.1, 37.2,
        34.3, 31.4, 28.5, 25.6, 22.7, 19.8],

    4: [62.7, 60.3, 57.9, 55.5, 53.1, 50.7, 48.3,
        45.9, 43.5, 41.1, 38.7, 36.3, 33.9, 31.5,
        29.1, 26.7, 24.3, 21.9, 19.5, 17.1],

    5: [48.9, 47.0, 45.1, 43.2, 41.3, 39.4, 37.5,
        35.6, 33.7, 31.8, 29.9, 28.0, 26.1, 24.2,
        22.3, 20.4, 18.5, 16.6, 14.7, 12.8],

    6: [34.1, 32.8, 31.5, 30.2, 28.9, 27.6, 26.3,
        25.0, 23.7, 22.4, 21.1, 19.8, 18.5, 17.2,
        15.9, 14.6, 13.3, 12.0, 10.7, 9.4],

    7: [19.7, 19.0, 18.3, 17.6, 16.9, 16.2, 15.5,
        14.8, 14.1, 13.4, 12.7, 12.0, 11.3, 10.6,
        9.9, 9.2, 8.5, 7.8, 7.1, 6.4],

    8: [8.1, 7.8, 7.5, 7.2, 6.9, 6.6, 6.3, 6.0,
        5.7, 5.4, 5.1, 4.8, 4.5, 4.2, 3.9, 3.6,
        3.3, 3.0, 2.7, 2.4],

    9: [1.4, 1.3, 1.2, 1.1, 1.0, 0.9, 0.8, 0.7,
        0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.1, 0.1,
        0.1, 0.1, 0.1, 0.1],
}


def win_probability(score: int, wickets: int, balls_bowled: int,
                    target: int = 0, innings: int = 1) -> dict:
    """
    Calculate win probability and projected scores using DLS resources.

    Args:
        score: Runs scored so far
        wickets: Wickets fallen (0-9)
        balls_bowled: Total balls bowled so far in this innings
        target: Target score (only relevant for 2nd innings)
        innings: 1 or 2

    Returns:
        Dictionary with projected scores, run rates, and win probability.

    Index logic:
        completed_overs = balls_bowled // 6
        For over 8 ball 1: balls_bowled=43, completed_overs=7, table index=7.
    """
    # Clamp wickets to valid range
    wickets = max(0, min(9, wickets))
    completed_overs = balls_bowled // 6
    # Clamp completed_overs to 0-19 for table lookup
    completed_overs = max(0, min(19, completed_overs))

    # Current run rate
    overs_bowled_decimal = balls_bowled / 6.0 if balls_bowled > 0 else 0.001
    current_rr = round(score / overs_bowled_decimal, 2) if balls_bowled > 0 else 0.0

    if innings == 1:
        # --- FIRST INNINGS: Project final score ---
        # Resources at start of innings (0 wickets, 0 overs completed)
        resources_at_start = DLS_RESOURCE_TABLE[0][0]  # 100.0

        # Resources remaining now (current wickets, current completed overs)
        resources_remaining = DLS_RESOURCE_TABLE[wickets][completed_overs]

        # Resources used so far
        resources_used = resources_at_start - resources_remaining
        resources_used_pct = round(resources_used, 1)

        # Project final score: score / (resources_used / total_resources)
        if resources_used > 0:
            projected_score = round(score * (resources_at_start / resources_used))
        else:
            projected_score = score

        return {
            "innings": 1,
            "score": score,
            "wickets": wickets,
            "balls_bowled": balls_bowled,
            "completed_overs": completed_overs,
            "current_rr": current_rr,
            "projected_score": projected_score,
            "resources_used_pct": resources_used_pct,
            "resources_remaining_pct": round(resources_remaining, 1),
        }

    else:
        # --- SECOND INNINGS: Chase probability ---
        runs_needed = target - score
        balls_left = 120 - balls_bowled
        overs_left_decimal = balls_left / 6.0 if balls_left > 0 else 0.001

        required_rr = round(runs_needed / overs_left_decimal, 2) if balls_left > 0 else 999.0

        # Resources remaining for batting side
        resources_remaining = DLS_RESOURCE_TABLE[wickets][completed_overs]

        # Win probability based on required RR vs par RR of 9.0
        par_rr = 9.0
        if required_rr <= 0:
            # Already won or about to win
            batting_win_prob = 95.0
        else:
            # Base probability: how comfortable is the chase
            rr_ratio = par_rr / required_rr
            base_prob = rr_ratio * 50  # At par RR, 50% chance

            # Adjust for wickets in hand
            wicket_factor = (10 - wickets) / 10.0
            batting_win_prob = base_prob * wicket_factor

        # Cap between 5% and 95%
        batting_win_prob = max(5.0, min(95.0, round(batting_win_prob, 1)))

        return {
            "innings": 2,
            "score": score,
            "wickets": wickets,
            "balls_bowled": balls_bowled,
            "completed_overs": completed_overs,
            "target": target,
            "runs_needed": runs_needed,
            "balls_left": balls_left,
            "current_rr": current_rr,
            "required_rr": required_rr,
            "batting_win_prob": batting_win_prob,
            "resources_remaining_pct": round(resources_remaining, 1),
        }
