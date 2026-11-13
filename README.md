<!-- readme-refresh 2026-11 -->
<div align="center">

# 📉 Paytm Stock Dashboard

**Paytm's share price since IPO, annotated with key events and compared with peers**

<img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python" /> <img src="https://img.shields.io/badge/pandas-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="pandas" /> <img src="https://img.shields.io/badge/yfinance-720E9E?style=for-the-badge&logo=yahoo&logoColor=white" alt="yfinance" /> <img src="https://img.shields.io/badge/Power_BI-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI" />

</div>

## ✨ Highlights

- Four-script pipeline: prices, events, competitors, clean and merge
- Compared with Jio Financial, HDFC Bank, ICICI Bank and SBI
- Power BI dashboards

<!-- body -->
Power BI dashboard of Paytm (One97 Communications, `PAYTM.NS`) share price since its IPO, annotated with key events
(demonetisation, COVID lockdown, IPO) and compared with listed peers (Jio Financial, HDFC Bank, ICICI Bank, SBI).

## Pipeline

| Script | What it does |
|---|---|
| `scripts/01_paytm_data.py` | Downloads Paytm price history with yfinance → `data/raw/paytm_stock.csv` |
| `scripts/02_events_data.py` | Writes the event timeline → `data/raw/events.csv` |
| `scripts/03_competitors_data.py` | Downloads peer price history and basic info → `data/raw/competitors/` |
| `scripts/04_clean_merge.py` | Cleans and merges everything → `data/processed/` |

The dashboard files are in `powerbi/` (open in Power BI Desktop); they read the files in `data/processed/`.

## Run

```bash
pip install pandas yfinance
python scripts/01_paytm_data.py
python scripts/02_events_data.py
python scripts/03_competitors_data.py
python scripts/04_clean_merge.py
```

---

<div align="center"><sub>Built by <a href="https://github.com/Mokshitsharma">Mokshit Sharma</a> · <a href="https://mokshitsharma27.vercel.app/">Portfolio</a> · <a href="https://www.linkedin.com/in/mokshit-sharma-75b5ab305">LinkedIn</a></sub></div>
