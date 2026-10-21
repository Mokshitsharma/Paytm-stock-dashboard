"""
04_clean_merge.py
Author: Mokshit Sharma
Description:
    Clean and prepare processed datasets for Power BI. Produces:
      - data/processed/paytm_stock_clean.csv
      - data/processed/events_clean.csv
      - data/processed/competitors_stock_clean.csv
      - data/processed/competitors_info_clean.csv
      - data/processed/final_dataset.csv (a simple paytm-centered merged export)
"""

import os
import pandas as pd
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
RAW_DIR = os.path.join(BASE_DIR, "data", "raw")
PROC_DIR = os.path.join(BASE_DIR, "data", "processed")
os.makedirs(PROC_DIR, exist_ok=True)

PAYTM_FILE = os.path.join(RAW_DIR, "paytm_stock.csv")
EVENTS_FILE = os.path.join(RAW_DIR, "events.csv")
COMP_HISTORY = os.path.join(RAW_DIR, "competitors", "competitors_stock_history.csv")
COMP_INFO = os.path.join(RAW_DIR, "competitors", "competitors_info.csv")

def safe_read_csv(path, **kwargs):
    try:
        return pd.read_csv(path, **kwargs)
    except FileNotFoundError:
        print(f"Warning: file not found: {path}")
        return None
    except Exception as e:
        print(f"Warning: failed reading {path}: {e}")
        return None

def normalize_datecol(df, col="Date"):
    if df is None or col not in df.columns:
        return df
    df[col] = pd.to_datetime(df[col], errors="coerce")
    # remove timezone info if present
    if pd.api.types.is_datetime64tz_dtype(df[col]):
        df[col] = df[col].dt.tz_convert(None).dt.tz_localize(None)
    return df

def main():
    paytm = safe_read_csv(PAYTM_FILE)
    events = safe_read_csv(EVENTS_FILE)
    comp_hist = safe_read_csv(COMP_HISTORY)
    comp_info = safe_read_csv(COMP_INFO)

    if paytm is None:
        print("ERROR: paytm_stock.csv missing. Run 01_paytm_data.py first.")
        return

    # Normalize and save clean paytm
    paytm = normalize_datecol(paytm, "Date")
    paytm.to_csv(os.path.join(PROC_DIR, "paytm_stock_clean.csv"), index=False)
    print(f"[{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}] Saved paytm_stock_clean.csv")

    if events is not None:
        events.to_csv(os.path.join(PROC_DIR, "events_clean.csv"), index=False)
        print("Saved events_clean.csv")

    if comp_hist is not None:
        comp_hist.to_csv(os.path.join(PROC_DIR, "competitors_stock_clean.csv"), index=False)
        print("Saved competitors_stock_clean.csv")

    if comp_info is not None:
        comp_info.to_csv(os.path.join(PROC_DIR, "competitors_info_clean.csv"), index=False)
        print("Saved competitors_info_clean.csv")

    # Create a simple final dataset: attach latest fundamentals (if any) to paytm rows
    final = paytm.copy()
    # if comp_info contains Paytm row use that; otherwise skip
    # (for stage 1 we keep final minimal)
    final.to_csv(os.path.join(PROC_DIR, "final_dataset.csv"), index=False)
    print(f"Saved final_dataset.csv to {os.path.join(PROC_DIR, 'final_dataset.csv')}")

if __name__ == "__main__":
    main()
