"""
01_paytm_data.py
Author: Mokshit Sharma
Description:
    Fetch Paytm (One97 Communications) stock history using yfinance and save to data/raw/paytm_stock.csv.
    Keeps things simple and robust: checks for yfinance and notifies if no data returned.
"""

import os
import sys
from datetime import datetime
import pandas as pd

# yfinance is required
try:
    import yfinance as yf
except Exception:
    print("Missing dependency: yfinance. Install with: pip install yfinance")
    raise

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
os.makedirs(RAW_DIR, exist_ok=True)

TICKER = "PAYTM.NS"
OUT_FILE = os.path.join(RAW_DIR, "paytm_stock.csv")

def log(msg):
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] {msg}")

def fetch_paytm_stock(period="5y"):
    log(f"Starting fetch for {TICKER} (period={period})")
    t = yf.Ticker(TICKER)
    hist = t.history(period=period)
    if hist is None or hist.empty:
        log("Warning: no historical data returned for Paytm. Check network or ticker.")
    hist = hist.reset_index()
    # ensure Date column exists and is named 'Date'
    if "Date" not in hist.columns:
        hist = hist.reset_index()
    hist.to_csv(OUT_FILE, index=False)
    log(f"Saved raw Paytm stock history to: {OUT_FILE}")

if __name__ == "__main__":
    fetch_paytm_stock()
