"""
02_events_data.py
Author: Mokshit Sharma
Description:
    Create a small CSV of key events for the Paytm story. This CSV is used in Power BI
    to annotate the stock timeline (Demonetisation, COVID, IPO, Soundbox etc.).
"""

import os
import csv
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

OUT_FILE = os.path.join(RAW_DIR, "events.csv")

EVENTS = [
    {"event": "Demonetisation", "date": "2016-11-08", "notes": "Demonetisation announced in India"},
    {"event": "Soundbox Launch (approx)", "date": "2019-01-01", "notes": "Paytm Soundbox rollout (approx)"},
    {"event": "COVID Lockdown", "date": "2020-03-25", "notes": "Nationwide lockdown begins"},
    {"event": "Paytm IPO", "date": "2021-11-18", "notes": "Paytm IPO listing date"}
]

def write_events():
    with open(OUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["event", "date", "notes"])
        writer.writeheader()
        for ev in EVENTS:
            writer.writerow(ev)
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Wrote events to {OUT_FILE}")

if __name__ == "__main__":
    write_events()
