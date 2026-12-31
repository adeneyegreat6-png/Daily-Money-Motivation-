"""Print the Metricool payload fields for every carousel on the given dates.
Usage: python3 schedule_list.py 2027-01-05 2027-01-06"""
import json, sys
from pathlib import Path
BASE = "https://raw.githubusercontent.com/adeneyegreat6-png/Daily-Money-Motivation-/main/carousels/slides"
ROOT = Path(__file__).resolve().parent.parent
TIMES = {1: "12:30:00", 2: "19:00:00"}
out = []
for date in sys.argv[1:]:
    day = json.loads((ROOT / "content" / f"{date}.json").read_text(encoding="utf-8"))
    for n, p in enumerate(day["posts"], 1):
        slot = p.get("slot", n)
        folder = f"{date}_{slot}_{p['key']}"
        slides = sorted(x.name for x in (ROOT / "slides" / folder).glob("*.jpg"))
        out.append({"when": f"{date}T{TIMES[slot]}", "text": p["cap"] + "\n\n" + p["tags"],
                    "media": [f"{BASE}/{folder}/{s}" for s in slides]})
print(json.dumps(out, ensure_ascii=False, indent=1))
