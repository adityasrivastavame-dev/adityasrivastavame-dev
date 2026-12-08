import json
import os
import re
from collections import defaultdict
import requests
from bs4 import BeautifulSoup

USERNAME = os.getenv("GITHUB_USERNAME", "adityasrivastavame-dev")
URL = f"https://github.com/users/{USERNAME}/contributions"

resp = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=30)
resp.raise_for_status()
soup = BeautifulSoup(resp.text, "html.parser")

tooltip_counts = {}
for tip in soup.find_all("tool-tip"):
    target = tip.get("for")
    text = tip.get_text(strip=True)
    m = re.match(r"(\d+)\s+contribution", text)
    tooltip_counts[target] = int(m.group(1)) if m else 0

days = []
for td in soup.select("td.ContributionCalendar-day"):
    date = td.get("data-date")
    if not date:
        continue
    level = int(td.get("data-level", "0"))
    count = tooltip_counts.get(td.get("id"), 0)
    days.append({"date": date, "count": count, "level": level})

days.sort(key=lambda d: d["date"])

total = sum(d["count"] for d in days)
best_day = max(days, key=lambda d: d["count"], default={"date": None, "count": 0})

longest = cur = 0
for d in days:
    if d["count"] > 0:
        cur += 1
        longest = max(longest, cur)
    else:
        cur = 0

current_streak = 0
for d in reversed(days):
    if d["count"] > 0:
        current_streak += 1
    elif current_streak > 0:
        break

monthly = defaultdict(int)
for d in days:
    monthly[d["date"][:7]] += d["count"]

os.makedirs("data", exist_ok=True)
with open("data/contributions.json", "w", encoding="utf-8") as f:
    json.dump(
        {
            "username": USERNAME,
            "total": total,
            "current_streak": current_streak,
            "longest_streak": longest,
            "best_day": best_day,
            "monthly_totals": dict(monthly),
            "days": days,
        },
        f,
        indent=2,
    )
print(f"Saved data/contributions.json ({total} contributions)")
