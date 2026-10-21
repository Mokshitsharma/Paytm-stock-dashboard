"""
03_competitor_data.py
Author: Mokshit Sharma
Description:
    Fetch competitor stock histories and basic fundamentals via yfinance and save into
    data/raw/competitors/*. CSVs:
      - data/raw/competitors/competitors_stock_history.csv
      - data/raw/competitors/competitors_info.csv
Notes:
    - We use listed proxies (banks/fintech-related) because PhonePe/GPay are not publicly listed.
"""

import os
import pandas as pd
from datetime import datetime

try:
    import yfinance as yf
except Exception:
    print("Missing dependency: yfinance. Install with: pip install yfinance")
    raise

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
COMP_DIR = os.path.join(BASE_DIR, "data", "raw", "competitors")
os.makedirs(COMP_DIR, exist_ok=True)

# Competitor tickers (listed proxies in India)
COMPETITORS = {
    "Jio Financial": "JIOFIN.NS",
    "HDFC Bank": "HDFCBANK.NS",
    "ICICI Bank": "ICICIBANK.NS",
    "SBI": "SBIN.NS"
}

HISTORY_OUT = os.path.join(COMP_DIR, "competitors_stock_history.csv")
INFO_OUT = os.path.join(COMP_DIR, "competitors_info.csv")

def log(msg):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}")

def fetch_competitors(period="5y"):
    log("Starting competitor data fetch...")
    all_hist = []
    all_info = []
    for name, ticker in COMPETITORS.items():
        log(f"Fetching {name} ({ticker})...")
        t = yf.Ticker(ticker)
        hist = t.history(period=period)
        if hist is None:
            log(f"Warning: no history for {ticker}")
            hist = pd.DataFrame()
        hist = hist.reset_index()
        hist["Company"] = name
        all_hist.append(hist)
        info = t.info or {}
        info_rec = {
            "Company": name,
            "Ticker": ticker,
            "marketCap": info.get("marketCap"),
            "trailingPE": info.get("trailingPE"),
            "priceToBook": info.get("priceToBook"),
            "totalRevenue": info.get("totalRevenue")
        }
        all_info.append(info_rec)

    if len(all_hist) > 0:
        pd.concat(all_hist, ignore_index=True).to_csv(HISTORY_OUT, index=False)
        log(f"Saved competitor history to {HISTORY_OUT}")
    pd.DataFrame(all_info).to_csv(INFO_OUT, index=False)
    log(f"Saved competitor info to {INFO_OUT}")

if __name__ == "__main__":
    fetch_competitors()
