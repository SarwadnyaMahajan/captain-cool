import sys
sys.path.insert(0, '.')
from tools.cricket_api import get_best_live_data

print("=== PBKS Test ===")
r1 = get_best_live_data("PBKS")
print(f"data_source: {r1['data_source']}")
print(f"fetched_at: {r1['fetched_at']}")
print(f"match_status: {r1.get('match_status', 'N/A')}")
print()

print("=== DC Test ===")
r2 = get_best_live_data("DC")
print(f"data_source: {r2['data_source']}")
print(f"fetched_at: {r2['fetched_at']}")
print(f"match_status: {r2.get('match_status', 'N/A')}")
