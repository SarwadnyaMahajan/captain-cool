"""
Match Data — IPL 2026 Season stats for today's matches (May 17, 2026).
Contains player stats, venue profiles, player handedness, and phase context.
"""

# ============================================================
# DICTIONARY 1 — TODAYS_PLAYER_STATS
# IPL 2026 season stats for all players in today's two matches
# ============================================================

TODAYS_PLAYER_STATS = {
    # ---- PBKS vs RCB — Match 61, HPCA Stadium Dharamshala, 3:30 PM IST ----

    # RCB Players
    "Virat Kohli": {
        "team": "RCB",
        "role": "Opener / Anchor",
        "matches": 12,
        "runs": 484,
        "average": 53.78,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Century vs KKR last match, dominates powerplay pace bowling",
        "notes": "RCB's most consistent batter this season, anchors the innings"
    },
    "Bhuvneshwar Kumar": {
        "team": "RCB",
        "role": "Pace bowler / Swing specialist",
        "matches": 12,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": 22,
        "economy": None,
        "form": "RCB pace leader, controls powerplay and death overs",
        "notes": "Swing specialist, 22 wickets from 12 matches"
    },
    "Rajat Patidar": {
        "team": "RCB",
        "role": "Captain / Middle order accelerator",
        "matches": 12,
        "runs": 337,
        "average": None,
        "strike_rate": 192.57,
        "wickets": None,
        "economy": None,
        "form": "Excellent against spin, middle order accelerator",
        "notes": "RCB captain, strike rate 192.57 this season"
    },
    "Josh Hazlewood": {
        "team": "RCB",
        "role": "Impact Player / Pace bowler",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Consistent pace and length, early wickets specialist",
        "notes": "RCB impact player option, Australian pace veteran"
    },
    "Jacob Bethell": {
        "team": "RCB",
        "role": "Opener",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left-handed opener, Phil Salt still unavailable",
        "notes": "Young English left-hander, replaces Phil Salt"
    },
    "Tim David": {
        "team": "RCB",
        "role": "Finisher / Death over power hitter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right-handed death over specialist",
        "notes": "RCB finisher, known for big hits in death overs"
    },
    "Krunal Pandya": {
        "team": "RCB",
        "role": "Left arm spin / Middle overs controller",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": 8,
        "economy": None,
        "form": "8 wickets for RCB, middle overs controller",
        "notes": "Left arm orthodox spinner, controls run flow in middle overs"
    },
    "Rasikh Salam Dar": {
        "team": "RCB",
        "role": "Pace bowler",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Young RCB pacer, right arm fast medium",
        "notes": "Emerging Indian fast bowler"
    },
    "Jacob Duffy": {
        "team": "RCB",
        "role": "Pace bowler",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "RCB pace option, right arm fast",
        "notes": "New Zealand pacer"
    },
    "Devdutt Padikkal": {
        "team": "RCB",
        "role": "Middle order batter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left-handed batter, middle order",
        "notes": "RCB left-handed middle order option"
    },
    "Jitesh Sharma": {
        "team": "RCB",
        "role": "Wicketkeeper batter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Wicketkeeper batter",
        "notes": "RCB wicketkeeper"
    },

    # PBKS Players
    "Cooper Connolly": {
        "team": "PBKS",
        "role": "Aggressive opener",
        "matches": None,
        "runs": 436,
        "average": None,
        "strike_rate": 162.0,
        "wickets": None,
        "economy": None,
        "form": "Left-handed aggressive opener, attacks pace bowling well",
        "notes": "PBKS opener, 436 runs at SR 162, Australian left-hander"
    },
    "Arshdeep Singh": {
        "team": "PBKS",
        "role": "Left arm fast medium / Swing and yorkers",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": 13,
        "economy": None,
        "form": "13 wickets for PBKS, swing and yorkers specialist",
        "notes": "Left arm fast medium, death over yorker specialist"
    },
    "Shreyas Iyer": {
        "team": "PBKS",
        "role": "Captain / Middle order anchor",
        "matches": None,
        "runs": 396,
        "average": 49.50,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Single digit score last match vs MI, under pressure",
        "notes": "PBKS captain, 396 runs at avg 49.50, right-handed"
    },
    "Azmatullah Omarzai": {
        "team": "PBKS",
        "role": "All-rounder / Right arm medium pace",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Best performer last match: 38 runs plus 2 wickets",
        "notes": "PBKS all-rounder, Afghan international, right arm medium pace"
    },
    "Marco Jansen": {
        "team": "PBKS",
        "role": "Pace all-rounder",
        "matches": 12,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": 7,
        "economy": None,
        "form": "Struggling this season, 7 wickets from 12 at avg 64.28",
        "notes": "South African left arm fast, inconsistent in IPL 2026"
    },
    "Lockie Ferguson": {
        "team": "PBKS",
        "role": "Express pace bowler",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Express pace, generates bounce and raw speed",
        "notes": "PBKS pace spearhead, New Zealand express pacer"
    },
    "Harpreet Brar": {
        "team": "PBKS",
        "role": "Left arm spinner",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Middle overs option, left arm orthodox",
        "notes": "PBKS left arm spinner"
    },
    "Priyansh Arya": {
        "team": "PBKS",
        "role": "Aggressive opener",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left-handed aggressive opener",
        "notes": "PBKS opener, left-handed, aggressive"
    },
    "Yuzvendra Chahal": {
        "team": "PBKS",
        "role": "Impact Player / Leg spin",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right arm leg break, effective on turning and slow surfaces",
        "notes": "PBKS impact player, leg spinner, less effective on flat pitches"
    },
    "Suryansh Shedge": {
        "team": "PBKS",
        "role": "Middle order batter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Young middle order batter",
        "notes": "PBKS young Indian talent"
    },
    "Shashank Singh": {
        "team": "PBKS",
        "role": "Lower middle order hitter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Lower middle order hitter",
        "notes": "PBKS finisher option"
    },

    # ---- DC vs RR — Match 62, Arun Jaitley Stadium Delhi, 7:30 PM IST ----

    # DC Players
    "KL Rahul": {
        "team": "DC",
        "role": "Opener / Primary anchor",
        "matches": None,
        "runs": 477,
        "average": None,
        "strike_rate": 177.98,
        "wickets": None,
        "economy": None,
        "form": "Orange Cap rank 5, middle overs strike rate 211",
        "notes": "DC opener, 477 runs at SR 177.98, right-handed anchor"
    },
    "Axar Patel": {
        "team": "DC",
        "role": "Captain / Left arm spin all-rounder",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "56 runs off 30 balls last match vs PBKS, key middle overs bowler",
        "notes": "DC captain, left-handed bat, left arm spin, all-rounder"
    },
    "Mitchell Starc": {
        "team": "DC",
        "role": "Left arm fast / Swing bowler",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "2 wickets last match, dangerous with new ball",
        "notes": "DC left arm fast, left-handed bat, swing specialist"
    },
    "David Miller": {
        "team": "DC",
        "role": "Finisher / Death over specialist",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "51 runs last match vs PBKS, left-handed death over specialist",
        "notes": "DC finisher, South African left-hander, power hitter"
    },
    "Kuldeep Yadav": {
        "team": "DC",
        "role": "Left arm wrist spin",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Middle overs wicket taker, wrist spin",
        "notes": "DC left arm wrist spin, chinaman bowler"
    },
    "Tristan Stubbs": {
        "team": "DC",
        "role": "Middle order batter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right-handed middle order",
        "notes": "DC middle order, South African right-hander"
    },
    "Ben Duckett": {
        "team": "DC",
        "role": "Opener option",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left-handed opener option",
        "notes": "DC left-handed opener, English batter"
    },
    "Madhav Tiwari": {
        "team": "DC",
        "role": "Young all-rounder / Impact player candidate",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "18 not out plus 2 wickets last match, key impact player",
        "notes": "DC young all-rounder, impact player candidate"
    },

    # RR Players
    "Yashasvi Jaiswal": {
        "team": "RR",
        "role": "Opener / Aggressive left-hander",
        "matches": 11,
        "runs": 315,
        "average": None,
        "strike_rate": 159.0,
        "wickets": None,
        "economy": None,
        "form": "Left-handed opener, aggressive from ball one",
        "notes": "RR opener, 315 runs at SR 159, 11 matches"
    },
    "Vaibhav Suryavanshi": {
        "team": "RR",
        "role": "Aggressive opener",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "36 off 16 balls last match vs GT, teenage power hitter",
        "notes": "RR aggressive left-handed opener, youngest IPL talent"
    },
    "Riyan Parag": {
        "team": "RR",
        "role": "Captain / Middle order",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right-handed middle order, hamstring doubtful",
        "notes": "RR captain, hamstring injury concern for this match"
    },
    "Jofra Archer": {
        "team": "RR",
        "role": "Express pace bowler",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right arm express pace, powerplay wicket taker, bouncer specialist",
        "notes": "RR pace spearhead, England express pacer"
    },
    "Ravindra Jadeja": {
        "team": "RR",
        "role": "Left arm spin all-rounder",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left arm spin, middle overs controller",
        "notes": "RR all-rounder, right-handed bat, left arm spin"
    },
    "Ravi Bishnoi": {
        "team": "RR",
        "role": "Leg spin / Middle overs specialist",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right arm leg spin, middle overs specialist",
        "notes": "RR leg spinner, aggressive middle overs option"
    },
    "Shubman Dube": {
        "team": "RR",
        "role": "Middle order batter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right-handed middle order",
        "notes": "RR middle order batter"
    },
    "Shimron Hetmyer": {
        "team": "RR",
        "role": "Power hitter / Lower middle order",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left-handed power hitter, lower middle order",
        "notes": "RR finisher, West Indian left-hander"
    },
    "Dhruv Jurel": {
        "team": "RR",
        "role": "Wicketkeeper batter",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Wicketkeeper batter",
        "notes": "RR wicketkeeper"
    },
    "Nandre Burger": {
        "team": "RR",
        "role": "Left arm fast medium",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Left arm fast medium",
        "notes": "RR left arm pacer, South African"
    },
    "Sandeep Sharma": {
        "team": "RR",
        "role": "Right arm medium pace",
        "matches": None,
        "runs": None,
        "average": None,
        "strike_rate": None,
        "wickets": None,
        "economy": None,
        "form": "Right arm medium pace, swing bowler",
        "notes": "RR medium pacer, experienced IPL campaigner"
    },
}


# ============================================================
# DICTIONARY 2 — TODAYS_VENUE_DATA
# ============================================================

TODAYS_VENUE_DATA = {
    "HPCA Stadium Dharamshala": {
        "full_name": "HPCA Stadium, Dharamshala",
        "city": "Dharamshala",
        "avg_ipl_2026_score": "205+",
        "both_matches_this_season": "Both exceeded 200",
        "dew_factor": "No dew — afternoon match starting 3:30 PM IST",
        "pitch": "Flat pitch, true bounce, pace gets early swing",
        "outfield": "Fast outfield, short boundaries, high altitude",
        "spin_factor": "Spin not very effective on this surface",
        "toss": "PBKS won toss and chose to field first",
        "batting_first": "RCB batting first as a result",
        "powerplay": "Pace swings early, 50+ runs expected in powerplay",
        "middle_overs": "Flat surface, batters dominate freely",
        "death_overs": "200+ is the norm at this venue",
        "key_insight": "High-altitude venue with short boundaries — pace swings early but batting dominates after powerplay. 200+ is par.",
    },
    "Arun Jaitley Stadium Delhi": {
        "full_name": "Arun Jaitley Stadium, Delhi",
        "city": "Delhi",
        "avg_ipl_2026_score": "183",
        "chasing_record": "Chasing wins 80% — 5 of 6 matches this season",
        "dew_factor": "Dew expected — evening match at 7:30 PM IST",
        "pitch": "Flat pitch, batter friendly, short boundaries",
        "spin_factor": "Spinners get slight assistance in middle overs as surface slows down after over 12",
        "toss_advice": "Toss winner strongly advised to bowl first",
        "dew_impact": "Dew makes bowling very tough in death overs",
        "last_match": "DC chased 226 successfully last match here",
        "key_insight": "Dew venue — chasing wins 80%. Spinners useful in middle overs before dew arrives. 183 is average but 200+ chaseable.",
    },
}


# ============================================================
# DICTIONARY 3 — PLAYER_HANDEDNESS
# Maps every player to batting hand and bowling style
# ============================================================

PLAYER_HANDEDNESS = {
    # RCB Players
    "Virat Kohli": {"batting": "right", "bowling": "right arm medium"},
    "Bhuvneshwar Kumar": {"batting": "right", "bowling": "right arm fast medium, swing"},
    "Rajat Patidar": {"batting": "right", "bowling": None},
    "Josh Hazlewood": {"batting": "right", "bowling": "right arm fast"},
    "Jacob Bethell": {"batting": "left", "bowling": "right arm off break"},
    "Tim David": {"batting": "right", "bowling": "right arm off break"},
    "Krunal Pandya": {"batting": "left", "bowling": "left arm orthodox spin"},
    "Rasikh Salam Dar": {"batting": "right", "bowling": "right arm fast medium"},
    "Jacob Duffy": {"batting": "right", "bowling": "right arm fast"},
    "Devdutt Padikkal": {"batting": "left", "bowling": None},
    "Jitesh Sharma": {"batting": "right", "bowling": None},

    # PBKS Players
    "Cooper Connolly": {"batting": "left", "bowling": "left arm orthodox spin"},
    "Arshdeep Singh": {"batting": "left", "bowling": "left arm fast medium"},
    "Shreyas Iyer": {"batting": "right", "bowling": "right arm medium"},
    "Azmatullah Omarzai": {"batting": "right", "bowling": "right arm medium pace"},
    "Marco Jansen": {"batting": "left", "bowling": "left arm fast"},
    "Lockie Ferguson": {"batting": "right", "bowling": "right arm fast"},
    "Harpreet Brar": {"batting": "left", "bowling": "left arm orthodox spin"},
    "Priyansh Arya": {"batting": "left", "bowling": None},
    "Yuzvendra Chahal": {"batting": "right", "bowling": "right arm leg break"},
    "Suryansh Shedge": {"batting": "right", "bowling": None},
    "Shashank Singh": {"batting": "right", "bowling": "right arm medium"},

    # DC Players
    "KL Rahul": {"batting": "right", "bowling": None},
    "Axar Patel": {"batting": "left", "bowling": "left arm orthodox spin"},
    "Mitchell Starc": {"batting": "left", "bowling": "left arm fast"},
    "David Miller": {"batting": "left", "bowling": None},
    "Kuldeep Yadav": {"batting": "left", "bowling": "left arm wrist spin (chinaman)"},
    "Tristan Stubbs": {"batting": "right", "bowling": None},
    "Ben Duckett": {"batting": "left", "bowling": None},
    "Madhav Tiwari": {"batting": "right", "bowling": "right arm medium"},

    # RR Players
    "Yashasvi Jaiswal": {"batting": "left", "bowling": "right arm leg break"},
    "Vaibhav Suryavanshi": {"batting": "left", "bowling": "left arm medium"},
    "Riyan Parag": {"batting": "right", "bowling": "right arm off break"},
    "Jofra Archer": {"batting": "right", "bowling": "right arm fast"},
    "Ravindra Jadeja": {"batting": "left", "bowling": "left arm orthodox spin"},
    "Ravi Bishnoi": {"batting": "right", "bowling": "right arm leg break"},
    "Shubman Dube": {"batting": "right", "bowling": "right arm medium"},
    "Shimron Hetmyer": {"batting": "left", "bowling": None},
    "Dhruv Jurel": {"batting": "right", "bowling": None},
    "Nandre Burger": {"batting": "left", "bowling": "left arm fast medium"},
    "Sandeep Sharma": {"batting": "right", "bowling": "right arm medium pace"},
}


# ============================================================
# DICTIONARY 4 — PHASE_CONTEXT
# IPL 2026 phase-wise rules, averages, and strategies
# ============================================================

PHASE_CONTEXT = {
    "powerplay": {
        "overs": "1–6",
        "fielding_restriction": "Only 2 fielders allowed outside the 30-yard circle",
        "ipl_2026_avg_run_rate": 9.2,
        "strategy": [
            "Use pace openers with new ball swing",
            "Aggressive batting — powerplay specialists at the crease",
            "Target gaps inside the ring with limited outfield protection",
            "Swing bowling is most effective in these overs",
            "Set attacking fields — slips, gully, short leg",
        ],
    },
    "middle": {
        "overs": "7–15",
        "fielding_restriction": "4 fielders allowed outside the 30-yard circle",
        "ipl_2026_avg_run_rate": 8.1,
        "strategy": [
            "Spinner trap — bring on spinners to build dot ball pressure",
            "Remove the set batter to break partnerships",
            "Build pressure with 2-3 dot balls per over",
            "Use variations — slower balls, cutters, off-pace deliveries",
            "Spread the field to cut off boundaries",
        ],
    },
    "death": {
        "overs": "16–20",
        "fielding_restriction": "5 fielders allowed outside the 30-yard circle",
        "ipl_2026_avg_run_rate": 11.4,
        "strategy": [
            "Yorkers and wide yorkers are the primary weapon",
            "Pace variation — mix slower balls with express pace",
            "Power hitters come in to bat — expect big hitting",
            "Long-on, deep midwicket, and third man are key positions",
            "Avoid full tosses and length balls at all costs",
        ],
    },
}
