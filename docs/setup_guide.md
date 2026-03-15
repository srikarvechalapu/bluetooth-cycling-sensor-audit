# Setup Guide

How to reproduce the full analysis from scratch.

---

## Prerequisites

- **Python 3.9+** (tested on 3.11.9)
- **pip** package manager
- A modern browser (for the HTML dashboard)

---

## Step 1: Clone the project

```bash
git clone https://github.com/srikarvechalapu/bluetooth-cycling-sensor-audit.git
cd bluetooth-cycling-sensor-audit
```

---

## Step 2: Install dependencies

```bash
pip install pandas numpy scipy matplotlib jupyter openpyxl
```

| Package | Purpose |
|---------|---------|
| pandas | Data loading, manipulation, deduplication |
| numpy | Numerical operations |
| scipy | Statistical functions (z-score) |
| matplotlib | Charts and visualisations |
| jupyter | Running the analysis notebook |
| openpyxl | Excel export |

---

## Step 3: Run the cleaning pipeline

```bash
python scripts/run_analysis.py
```

This reads the three raw CSVs in `data/`, removes duplicates and outliers, fills missing values, and writes `cleaned_sensor_data.csv`.

---

## Step 4: Explore the results

**Notebook** — full analysis with inline charts:
```bash
jupyter notebook notebooks/sensor_data_quality_audit.ipynb
```

**Dashboard** — open `dashboard/sensor_quality_dashboard.html` in any browser. Charts load via Chart.js CDN (needs internet on first load).

**Excel report** — check `data/sensor_quality_report.xlsx` for summary tables across 6 sheets.

---

## Troubleshooting

| Issue | Fix |
|-------|-----|
| `ModuleNotFoundError` | Run `pip install pandas numpy scipy matplotlib jupyter openpyxl` |
| Charts not showing in dashboard | Check internet connection (Chart.js loads from CDN) |
| Excel export fails | `pip install openpyxl` |

---

*Built by Sai Srikar Vechalapu*
