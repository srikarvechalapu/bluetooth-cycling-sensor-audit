# Bluetooth Cycling Sensor Data Quality Audit

> Audit raw Bluetooth cycling sensor data for signal dropout, duplicate readings, and outlier spikes — then measure how dirty data shifts FTP estimates.

---

## What I Built

A data quality benchmark pipeline that ingests raw Bluetooth cycling sensor data from three sources (Golden Cheetah, Garmin/Wahoo FIT exports, simulated noisy BLE streams), validates it against missing values, duplicates, and outlier spikes, and measures how dirty data shifts FTP estimates — the key metric cyclists train by.

---

## Key Findings

| # | Insight | Data Point | So What? |
|---|---------|-----------|----------|
| 1 | **Power sensors have the highest missing-value rate** | ~9-11% missing across noisy streams | Most important metric but least reliable — always validate |
| 2 | **BLE sensors double-write more than expected** | 4-7% duplicate rate on Garmin/Wahoo and noisy streams | Dedup must be the first pipeline step |
| 3 | **IQR catches outliers z-score misses** | Both found 4 outliers, but IQR bounds are tighter | Safer default for cycling power data |
| 4 | **Dirty data inflates FTP by 5-15%** | Raw FTP ~12W higher than cleaned | Shifts a rider from Zone 3 to Zone 4 |
| 5 | **Cadence sensors are the most reliable** | <7% missing, near-zero duplicates | Use cadence as anchor when cross-validating streams |

---

## How to Use

**Dashboard** — open `dashboard/sensor_quality_dashboard.html` in any browser (no server needed, charts are interactive).

**Notebook** — open `notebooks/sensor_data_quality_audit.ipynb` in Jupyter and run all cells.

---

## Tech Stack

| Tool | Why I Chose It |
|------|---------------|
| **Python (pandas, SciPy, NumPy)** | Industry-standard data manipulation and statistical testing |
| **Jupyter Notebook** | Interactive analysis with inline visualisations |
| **Matplotlib** | Publication-quality charts for box plots, histograms, and overlays |
| **Excel (openpyxl)** | Summary tables for stakeholders who prefer spreadsheets |

---

## Challenges & Solutions

| Challenge | Solution |
|-----------|----------|
| **No public BLE cycling datasets with known error rates** | Built realistic test data with configurable error injection |
| **Z-score and IQR disagree on skewed power data** | Ran both side-by-side and compared detection rates and bounds |
| **FTP is sensitive to which readings are included** | Tested sensitivity at 0-30% corruption levels using 95%-of-best-20min proxy |
| **Three sources have different schemas** | Standardised to common schema before union, handling device_id presence/absence |

---

## Project Structure

```
bluetooth-cycling-sensor-audit/
├── README.md
├── .gitignore
│
├── data/
│   ├── 01_golden_cheetah_power.csv     # Golden Cheetah power/cadence data (150 rows)
│   ├── 02_garmin_wahoo_fit.csv         # Garmin/Wahoo FIT export with duplicates (129 rows)
│   ├── 03_simulated_noisy_stream.csv   # Noisy BLE stream with injected errors (141 rows)
│   ├── cleaned_sensor_data.csv         # Cleaned unified dataset (396 rows)
│   └── sensor_quality_report.xlsx      # Excel report with 6 analysis sheets
│
├── scripts/
│   └── run_analysis.py                 # Merge, clean, and export cleaned dataset
│
├── notebooks/
│   └── sensor_data_quality_audit.ipynb # Full analysis notebook (30 cells)
│
├── dashboard/
│   └── sensor_quality_dashboard.html   # Interactive HTML dashboard (Chart.js)
│
├── docs/
│   └── setup_guide.md                  # Setup instructions
│
└── screenshots/
    ├── missing_value_rates.png
    ├── outlier_detection_comparison.png
    ├── duplicate_rates.png
    ├── before_after_comparison.png
    └── ftp_impact_analysis.png
```

---

## How to Reproduce

### 1. Clone & install
```bash
git clone https://github.com/srikarvechalapu/bluetooth-cycling-sensor-audit.git
cd bluetooth-cycling-sensor-audit
pip install pandas numpy scipy matplotlib jupyter openpyxl
```

### 2. Run the cleaning pipeline
```bash
python scripts/run_analysis.py
```

### 3. Explore
Open `dashboard/sensor_quality_dashboard.html` in your browser, or launch the notebook:
```bash
jupyter notebook notebooks/sensor_data_quality_audit.ipynb
```

---

## What I'd Build Next

| Enhancement | Why It Matters |
|-------------|---------------|
| **Real FIT file parser** (fitparse) | Move from test data to real Garmin/Wahoo files |
| **Streaming anomaly detection** (rolling z-score) | Catch bad data in real-time, not just in batch |
| **Cross-sensor correlation** | Detect when power and cadence disagree — strong malfunction signal |
| **ANT+ vs BLE comparison** | Different protocols have different dropout patterns |

---

*Built by Sai Srikar Vechalapu*
