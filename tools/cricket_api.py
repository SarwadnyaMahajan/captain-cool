"""
Cricket API Tool — Player stats, venue profiles, bowler quota tracking,
and live match data fetching from CricAPI / Cricbuzz / ESPNCricinfo with hardcoded fallback.
4-tier data resilience: CricAPI → Cricbuzz scrape → ESPN scrape → hardcoded.
"""

import os
import re
import requests
from datetime import datetime
from bs4 import BeautifulSoup
from dotenv import load_dotenv

# Add parent directory to path for imports
import sys
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from data.match_data import TODAYS_PLAYER_STATS, TODAYS_VENUE_DATA, PLAYER_HANDEDNESS

load_dotenv()


# ============================================================
# FUNCTION 1 — get_player_stats
# ============================================================

def get_player_stats(player_name: str) -> dict:
    """
    Look up a player's IPL 2026 season stats and handedness.
    Combines TODAYS_PLAYER_STATS and PLAYER_HANDEDNESS into one dictionary.
    Always returns something — never raises an error.

    Args:
        player_name: Full name of the player (e.g. "Virat Kohli")

    Returns:
        Dictionary with player stats, handedness, and data source.
    """
    try:
        stats = TODAYS_PLAYER_STATS.get(player_name, None)
        handedness = PLAYER_HANDEDNESS.get(player_name, None)

        if stats is None and handedness is None:
            # Try partial match
            for name in TODAYS_PLAYER_STATS:
                if player_name.lower() in name.lower() or name.lower() in player_name.lower():
                    stats = TODAYS_PLAYER_STATS[name]
                    handedness = PLAYER_HANDEDNESS.get(name, None)
                    player_name = name
                    break

        if stats is None:
            return {
                "player_name": player_name,
                "found": False,
                "data_source": "match_data_hardcoded",
                "note": f"Player '{player_name}' not found in today's match data",
            }

        result = {
            "player_name": player_name,
            "found": True,
            "data_source": "match_data_hardcoded",
        }
        result.update(stats)

        if handedness:
            result["batting_hand"] = handedness.get("batting", "unknown")
            result["bowling_style"] = handedness.get("bowling", None)
        else:
            result["batting_hand"] = "unknown"
            result["bowling_style"] = None

        return result

    except Exception as e:
        return {
            "player_name": player_name,
            "found": False,
            "data_source": "match_data_hardcoded",
            "error": str(e),
        }


# ============================================================
# FUNCTION 2 — get_venue_profile
# ============================================================

def get_venue_profile(venue: str) -> dict:
    """
    Fuzzy match a venue name against TODAYS_VENUE_DATA.
    Case-insensitive partial matching.

    Args:
        venue: Venue name or partial name (e.g. "Dharamshala" or "Delhi")

    Returns:
        Dictionary with venue profile and data source.
    """
    try:
        venue_lower = venue.lower()

        for key, profile in TODAYS_VENUE_DATA.items():
            if venue_lower in key.lower() or key.lower() in venue_lower:
                result = {"venue_name": key, "data_source": "match_data_hardcoded"}
                result.update(profile)
                return result

        # Also check city names within venue data
        for key, profile in TODAYS_VENUE_DATA.items():
            if venue_lower in profile.get("city", "").lower():
                result = {"venue_name": key, "data_source": "match_data_hardcoded"}
                result.update(profile)
                return result

        return {
            "venue_name": venue,
            "data_source": "unknown_venue",
            "pitch": "Balanced pitch — no specific data available",
            "avg_ipl_2026_score": "170-180 (generic estimate)",
            "dew_factor": "Unknown",
            "key_insight": "No venue-specific data. Assume balanced conditions.",
        }

    except Exception as e:
        return {
            "venue_name": venue,
            "data_source": "unknown_venue",
            "error": str(e),
        }


# ============================================================
# FUNCTION 3 — get_bowler_remaining_overs
# ============================================================

def get_bowler_remaining_overs(bowler: str, overs_bowled: int) -> dict:
    """
    Calculate remaining overs for a bowler in T20 cricket (max 4 overs).

    Args:
        bowler: Bowler name
        overs_bowled: Number of overs bowled so far (0-4)

    Returns:
        Dictionary with overs info and quota warnings.
    """
    overs_bowled = max(0, min(4, overs_bowled))
    overs_remaining = 4 - overs_bowled
    can_bowl = overs_remaining > 0
    quota_warning = overs_bowled >= 3

    result = {
        "bowler": bowler,
        "overs_bowled": overs_bowled,
        "overs_remaining": overs_remaining,
        "can_bowl": can_bowl,
        "quota_warning": quota_warning,
    }

    if overs_bowled == 4:
        result["message"] = f"{bowler} has completed their quota of 4 overs. CANNOT bowl again."
    elif overs_bowled == 3:
        result["message"] = f"{bowler} has bowled 3 overs — only 1 over remaining. Use wisely."
    else:
        result["message"] = f"{bowler} has {overs_remaining} overs remaining."

    return result


# ============================================================
# FUNCTION 4 — get_live_match_data (CricAPI)
# ============================================================

def get_live_match_data(match_keyword: str) -> dict:
    """
    Fetch live match data from cricapi.com.
    Tries /v1/cricScore to find the match, then /v1/match_scorecard for details.

    Args:
        match_keyword: Team name or keyword to search (e.g. "PBKS", "DC")

    Returns:
        Dictionary with live match data or hardcoded fallback.
    """
    try:
        api_key = os.getenv("CRIC_API_KEY", "").strip()
        if not api_key:
            print("[CricAPI] No CRIC_API_KEY found in environment. Skipping live fetch.")
            raise ValueError("No CRIC_API_KEY configured")

        # Step 1: Get all live/recent matches
        score_url = f"https://api.cricapi.com/v1/cricScore?apikey={api_key}"
        resp = requests.get(score_url, timeout=8)
        resp.raise_for_status()
        score_data = resp.json()

        if score_data.get("status") != "success":
            raise ValueError(f"CricAPI score endpoint failed: {score_data.get('status')}")

        matches = score_data.get("data", [])
        match_id = None
        matched_match = None

        # Step 2: Find ALL matching IPL matches
        matching_match_ids = []
        for match in matches:
            match_name = (match.get("matchType", "") + " " + match.get("t1", "") + " " + match.get("t2", "")).lower()
            series = match.get("series", "").lower()

            # Also check team names directly
            t1 = match.get("t1", "").lower()
            t2 = match.get("t2", "").lower()

            keyword_lower = match_keyword.lower()

            if (keyword_lower in t1 or keyword_lower in t2 or keyword_lower in match_name):
                if "indian premier league" in series or "ipl" in series:
                    matching_match_ids.append((match.get("id"), match))

        if not matching_match_ids:
            # Try broader search without series filter
            for match in matches:
                t1 = match.get("t1", "").lower()
                t2 = match.get("t2", "").lower()
                keyword_lower = match_keyword.lower()

                if keyword_lower in t1 or keyword_lower in t2:
                    matching_match_ids.append((match.get("id"), match))

        if not matching_match_ids:
            print(f"[CricAPI] No match found for keyword '{match_keyword}'")
            raise ValueError(f"No match found for '{match_keyword}'")

        # Step 3: Get full scorecard (try them until one succeeds)
        sc_data = None
        match_id = None
        matched_match = None
        
        for m_id, m_match in matching_match_ids:
            scorecard_url = f"https://api.cricapi.com/v1/match_scorecard?apikey={api_key}&id={m_id}"
            sc_resp = requests.get(scorecard_url, timeout=8)
            
            if sc_resp.status_code == 200:
                data = sc_resp.json()
                if data.get("status") == "success":
                    sc_data = data
                    match_id = m_id
                    matched_match = m_match
                    break
            
        if not sc_data:
            raise ValueError("CricAPI scorecard endpoint failed for all matching matches")

        match_data = sc_data.get("data", {})

        # Parse match status
        ms = match_data.get("ms", "").lower()
        if "result" in ms or "won" in match_data.get("status", "").lower():
            match_status = "result"
        elif "live" in ms or match_data.get("matchStarted", False):
            match_status = "live"
        else:
            match_status = "upcoming"

        # Parse scorecard innings
        scorecard = match_data.get("scorecard", match_data.get("score", []))
        
        top_batters = []
        top_bowlers = []
        current_score = "N/A"
        current_over = 0.0
        run_rate = 0.0
        batting_team = ""
        bowling_team = ""

        if isinstance(scorecard, list) and len(scorecard) > 0:
            # Get most recent innings
            latest = scorecard[-1] if scorecard else {}
            
            current_score = f"{latest.get('r', 'N/A')}/{latest.get('w', 'N/A')}"
            current_over = latest.get('o', 0.0)
            batting_team = latest.get('inning', '').replace(' Innings', '').strip()
            
            # Calculate run rate
            if current_over and float(current_over) > 0:
                run_rate = round(float(latest.get('r', 0)) / float(current_over), 2)

        # Parse from score array if scorecard not available
        score_arr = match_data.get("score", [])
        if isinstance(score_arr, list) and len(score_arr) > 0 and current_score == "N/A":
            latest = score_arr[-1]
            current_score = f"{latest.get('r', 'N/A')}/{latest.get('w', 'N/A')}"
            current_over = latest.get('o', 0.0)
            batting_team = latest.get('inning', '').replace(' Innings', '').strip()
            if current_over and float(current_over) > 0:
                run_rate = round(float(latest.get('r', 0)) / float(current_over), 2)

        # Try to extract batter and bowler data from scorecard details
        if isinstance(scorecard, list):
            for innings_data in scorecard:
                if isinstance(innings_data, dict):
                    batsmen = innings_data.get("batsman", innings_data.get("batting", []))
                    if isinstance(batsmen, list):
                        for b in batsmen[:4]:
                            if isinstance(b, dict):
                                top_batters.append({
                                    "name": b.get("name", b.get("batsman", "Unknown")),
                                    "runs": b.get("r", b.get("runs", 0)),
                                    "balls": b.get("b", b.get("balls", 0)),
                                    "strike_rate": b.get("sr", b.get("strike_rate", 0)),
                                })

                    bowlers = innings_data.get("bowler", innings_data.get("bowling", []))
                    if isinstance(bowlers, list):
                        for bw in bowlers[:4]:
                            if isinstance(bw, dict):
                                top_bowlers.append({
                                    "name": bw.get("name", bw.get("bowler", "Unknown")),
                                    "overs": bw.get("o", bw.get("overs", 0)),
                                    "runs": bw.get("r", bw.get("runs", 0)),
                                    "wickets": bw.get("w", bw.get("wickets", 0)),
                                    "economy": bw.get("eco", bw.get("economy", 0)),
                                })

        # Determine bowling team
        teams = [match_data.get("t1", ""), match_data.get("t2", "")]
        if matched_match:
            teams = [matched_match.get("t1", ""), matched_match.get("t2", "")]
        for t in teams:
            if t and t not in batting_team:
                bowling_team = t
                break

        return {
            "match_status": match_status,
            "current_score": current_score,
            "current_over": current_over,
            "run_rate": run_rate,
            "batting_team": batting_team,
            "bowling_team": bowling_team,
            "top_batters": top_batters,
            "top_bowlers": top_bowlers,
            "venue": match_data.get("venue", ""),
            "toss": match_data.get("toss", matched_match.get("toss", "") if matched_match else ""),
            "data_source": "cricapi.com live",
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        }

    except Exception as e:
        print(f"[CricAPI] Error fetching live data: {e}")
        # Fallback to hardcoded data
        return _get_hardcoded_fallback(match_keyword)


# ============================================================
# FUNCTION 5 — get_cricbuzz_match_data (Cricbuzz scraper)
# ============================================================

# Cricbuzz IPL match listing URL
CRICBUZZ_IPL_URL = "https://www.cricbuzz.com/cricket-series/9237/indian-premier-league-2026/matches"

def get_cricbuzz_match_data(match_keyword: str) -> dict:
    """
    Scrape live match data from Cricbuzz.
    Searches the IPL 2026 matches page, finds the matching match,
    then scrapes the live scorecard page.

    Args:
        match_keyword: Team name or keyword (e.g. "PBKS", "Punjab", "DC")

    Returns:
        Dictionary with scraped match data or fallback.
    """
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/126.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }

        # Step 1: Get the IPL matches listing page
        resp = requests.get(CRICBUZZ_IPL_URL, headers=headers, timeout=10)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        # Step 2: Find match link containing the keyword
        match_url = None
        keyword_lower = match_keyword.lower()

        # Cricbuzz uses <a> tags with match titles
        for link in soup.find_all("a", href=True):
            link_text = link.get_text(" ", strip=True).lower()
            href = link["href"]
            if keyword_lower in link_text and "/live-cricket-scores/" in href:
                match_url = "https://www.cricbuzz.com" + href if href.startswith("/") else href
                break

        # Also try matching on div text near links
        if not match_url:
            for div in soup.find_all(["div", "span", "a"]):
                text = div.get_text(" ", strip=True).lower()
                if keyword_lower in text:
                    # Find nearest link
                    parent_link = div.find_parent("a", href=True)
                    if parent_link and "/cricket-scores/" in parent_link["href"]:
                        href = parent_link["href"]
                        match_url = "https://www.cricbuzz.com" + href if href.startswith("/") else href
                        break

        if not match_url:
            print(f"[Cricbuzz] No match found for keyword '{match_keyword}'")
            raise ValueError(f"No Cricbuzz match found for '{match_keyword}'")

        print(f"[Cricbuzz] Found match URL: {match_url}")

        # Step 3: Scrape the match scorecard page
        match_resp = requests.get(match_url, headers=headers, timeout=10)
        match_resp.raise_for_status()
        match_soup = BeautifulSoup(match_resp.text, "html.parser")
        page_text = match_soup.get_text(" ", strip=True)

        # Extract score using regex patterns
        current_score = "N/A"
        current_over = 0.0
        run_rate = 0.0
        match_status = "unknown"
        batting_team = ""
        bowling_team = ""

        # Pattern: "TeamName 156/3 (17.2 Ovs)" or "156-3 (17.2)"
        score_patterns = re.findall(
            r'([A-Za-z\s]+?)\s*(\d+)[/-](\d+)\s*\((\d+\.?\d*)\s*(?:Ovs?|ov)', page_text
        )
        if score_patterns:
            team, runs, wickets, overs = score_patterns[-1]
            batting_team = team.strip()
            current_score = f"{runs}/{wickets}"
            current_over = float(overs)
            if current_over > 0:
                run_rate = round(int(runs) / current_over, 2)

        # Fallback: just find score pattern without team name
        if current_score == "N/A":
            simple_scores = re.findall(r'(\d{1,3})[/-](\d{1,2})\s*\((\d+\.?\d*)\s*(?:Ovs?|ov)', page_text)
            if simple_scores:
                runs, wickets, overs = simple_scores[-1]
                current_score = f"{runs}/{wickets}"
                current_over = float(overs)
                if current_over > 0:
                    run_rate = round(int(runs) / current_over, 2)

        # Determine match status
        page_lower = page_text.lower()
        if "live" in page_lower[:3000] or "need" in page_lower[:3000]:
            match_status = "live"
        elif "won" in page_lower[:3000] or "result" in page_lower[:3000]:
            match_status = "result"
        else:
            match_status = "upcoming"

        # Extract top batters from scorecard table
        top_batters = []
        batter_rows = re.findall(
            r'([A-Z][a-z]+(?:\s[A-Z][a-z]+)+)\s+(?:c\s|b\s|lbw|run out|not out|batting).*?(\d{1,3})\s+(\d{1,3})\s+\d+\s+\d+\s+([\d.]+)',
            page_text
        )
        for name, runs, balls, sr in batter_rows[:4]:
            top_batters.append({
                "name": name.strip(),
                "runs": int(runs),
                "balls": int(balls),
                "strike_rate": float(sr),
            })

        # Extract top bowlers
        top_bowlers = []
        bowler_rows = re.findall(
            r'([A-Z][a-z]+(?:\s[A-Z][a-z]+)+)\s+([\d.]+)\s+\d+\s+(\d+)\s+(\d+)\s+([\d.]+)',
            page_text
        )
        for name, overs, runs, wickets, eco in bowler_rows[:4]:
            top_bowlers.append({
                "name": name.strip(),
                "overs": float(overs),
                "runs": int(runs),
                "wickets": int(wickets),
                "economy": float(eco),
            })

        return {
            "match_status": match_status,
            "current_score": current_score,
            "current_over": current_over,
            "run_rate": run_rate,
            "batting_team": batting_team,
            "bowling_team": bowling_team,
            "top_batters": top_batters,
            "top_bowlers": top_bowlers,
            "venue": "",
            "toss": "",
            "data_source": "cricbuzz scrape",
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        }

    except Exception as e:
        print(f"[Cricbuzz] Error scraping match data: {e}")
        return _get_hardcoded_fallback(match_keyword)


# ============================================================
# FUNCTION 6 — get_espn_match_data (ESPNCricinfo scraper)
# ============================================================

def get_espn_match_data(match_url: str) -> dict:
    """
    Backup data source — scrape ESPNCricinfo match page using BeautifulSoup.

    Args:
        match_url: Full ESPNCricinfo match URL

    Returns:
        Dictionary with scraped match data or fallback.
    """
    try:
        headers = {
            "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                          "AppleWebKit/537.36 (KHTML, like Gecko) "
                          "Chrome/126.0.0.0 Safari/537.36",
            "Accept-Language": "en-US,en;q=0.9",
        }
        resp = requests.get(match_url, headers=headers, timeout=10)
        resp.raise_for_status()

        soup = BeautifulSoup(resp.text, "html.parser")
        page_text = soup.get_text(" ", strip=True)

        # Extract score using regex
        current_score = "N/A"
        current_over = 0.0
        run_rate = 0.0
        match_status = "unknown"
        batting_team = ""

        # Pattern: "TeamName 156/3 (17.2 ov)"
        score_with_team = re.findall(
            r'([A-Za-z\s]+?)\s*(\d+)/(\d+)\s*\((\d+\.?\d*)\s*ov', page_text
        )
        if score_with_team:
            team, runs, wickets, overs = score_with_team[-1]
            batting_team = team.strip()
            current_score = f"{runs}/{wickets}"
            current_over = float(overs)
            if current_over > 0:
                run_rate = round(int(runs) / current_over, 2)

        # Fallback: score without team
        if current_score == "N/A":
            score_patterns = re.findall(r'(\d+)/(\d+)\s*\((\d+\.?\d*)\s*ov\)', page_text)
            if score_patterns:
                runs, wickets, overs = score_patterns[-1]
                current_score = f"{runs}/{wickets}"
                current_over = float(overs)
                if current_over > 0:
                    run_rate = round(int(runs) / current_over, 2)

        # Check match status from page title or early text
        page_lower = page_text.lower()[:5000]
        if "live" in page_lower:
            match_status = "live"
        elif "won" in page_lower:
            match_status = "result"
        else:
            match_status = "upcoming"

        return {
            "match_status": match_status,
            "current_score": current_score,
            "current_over": current_over,
            "run_rate": run_rate,
            "batting_team": batting_team,
            "bowling_team": "",
            "top_batters": [],
            "top_bowlers": [],
            "venue": "",
            "toss": "",
            "data_source": "espncricinfo scrape",
            "fetched_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S IST"),
        }

    except Exception as e:
        print(f"[ESPN] Error scraping match data: {e}")
        return _get_hardcoded_fallback("unknown")


# ============================================================
# FUNCTION 7 — get_best_live_data (Master function — 4 tiers)
# ============================================================

def get_best_live_data(match_keyword: str, espn_url: str = None) -> dict:
    """
    Master function for fetching match data. Tries sources in order:
    1. CricAPI live data (API-based, most reliable)
    2. Cricbuzz web scrape (no API key needed)
    3. ESPNCricinfo web scrape (if URL provided)
    4. Hardcoded fallback from match_data.py (always works)

    The caller should never need to know which source was used —
    it just reads the data_source field.

    Args:
        match_keyword: Team name or keyword (e.g. "PBKS", "DC", "RCB")
        espn_url: Optional ESPNCricinfo match URL for backup

    Returns:
        Dictionary with match data, always includes data_source and fetched_at.
    """
    # Try 1: CricAPI
    result = get_live_match_data(match_keyword)
    if result.get("data_source") == "cricapi.com live":
        print(f"[LiveData] OK - Successfully fetched live data from CricAPI for '{match_keyword}'")
        return result

    # Try 2: Cricbuzz scrape
    cricbuzz_result = get_cricbuzz_match_data(match_keyword)
    if cricbuzz_result.get("data_source") == "cricbuzz scrape":
        print(f"[LiveData] OK - Using Cricbuzz scrape for '{match_keyword}'")
        return cricbuzz_result

    # Try 3: ESPNCricinfo scrape
    if espn_url:
        espn_result = get_espn_match_data(espn_url)
        if espn_result.get("data_source") == "espncricinfo scrape":
            print(f"[LiveData] OK - Using ESPNCricinfo scrape for '{match_keyword}'")
            return espn_result

    # Try 4: Hardcoded fallback
    print(f"[LiveData] WARN - Using hardcoded fallback for '{match_keyword}'")
    return result


# ============================================================
# HELPER — Hardcoded fallback data
# ============================================================

def _get_hardcoded_fallback(match_keyword: str) -> dict:
    """Return hardcoded fallback match data based on keyword."""
    keyword_lower = match_keyword.lower()

    if any(k in keyword_lower for k in ["pbks", "rcb", "punjab", "bangalore", "dharamshala"]):
        return {
            "match_status": "scheduled",
            "current_score": "N/A",
            "current_over": 0.0,
            "run_rate": 0.0,
            "batting_team": "Royal Challengers Bengaluru",
            "bowling_team": "Punjab Kings",
            "top_batters": [],
            "top_bowlers": [],
            "venue": "HPCA Stadium, Dharamshala",
            "toss": "PBKS won toss, elected to field",
            "data_source": "hardcoded fallback",
            "fetched_at": "N/A — API unavailable",
        }
    elif any(k in keyword_lower for k in ["dc", "rr", "delhi", "rajasthan"]):
        return {
            "match_status": "scheduled",
            "current_score": "N/A",
            "current_over": 0.0,
            "run_rate": 0.0,
            "batting_team": "Delhi Capitals",
            "bowling_team": "Rajasthan Royals",
            "top_batters": [],
            "top_bowlers": [],
            "venue": "Arun Jaitley Stadium, Delhi",
            "toss": "TBD",
            "data_source": "hardcoded fallback",
            "fetched_at": "N/A — API unavailable",
        }
    else:
        return {
            "match_status": "unknown",
            "current_score": "N/A",
            "current_over": 0.0,
            "run_rate": 0.0,
            "batting_team": "Unknown",
            "bowling_team": "Unknown",
            "top_batters": [],
            "top_bowlers": [],
            "venue": "Unknown",
            "toss": "Unknown",
            "data_source": "hardcoded fallback",
            "fetched_at": "N/A — API unavailable",
        }


# ============================================================
# Standalone test
# ============================================================

if __name__ == "__main__":
    print("=== Testing get_player_stats ===")
    print(get_player_stats("Virat Kohli"))
    print()
    print("=== Testing get_venue_profile ===")
    print(get_venue_profile("Dharamshala"))
    print()
    print("=== Testing get_bowler_remaining_overs ===")
    print(get_bowler_remaining_overs("Arshdeep Singh", 3))
    print()
    print("=== Testing get_best_live_data (PBKS) ===")
    print(get_best_live_data("PBKS"))
    print()
    print("=== Testing get_best_live_data (DC) ===")
    print(get_best_live_data("DC"))
