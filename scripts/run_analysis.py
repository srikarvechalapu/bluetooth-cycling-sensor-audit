"""Merge 3 raw sensor CSVs, clean quality issues, and output cleaned dataset."""

import pandas as pd
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")

# Load sources
gc = pd.read_csv(os.path.join(DATA_DIR, "01_golden_cheetah_power.csv"))
fit = pd.read_csv(os.path.join(DATA_DIR, "02_garmin_wahoo_fit.csv"))
noisy = pd.read_csv(os.path.join(DATA_DIR, "03_simulated_noisy_stream.csv"))

print(f"Loaded: golden_cheetah={len(gc)}, garmin_wahoo={len(fit)}, noisy_stream={len(noisy)}")

# Standardize columns — not all sources have device_id
for df in [gc, fit, noisy]:
    if "device_id" not in df.columns:
        df["device_id"] = "UNKNOWN"

combined = pd.concat([gc, fit, noisy], ignore_index=True)
combined["timestamp"] = pd.to_datetime(combined["timestamp"])
combined = combined.sort_values("timestamp").reset_index(drop=True)
total_raw = len(combined)

# Remove exact duplicates
before_dedup = len(combined)
combined = combined.drop_duplicates(
    subset=["timestamp", "sensor_type", "raw_value"]
).reset_index(drop=True)
n_dups = before_dedup - len(combined)
print(f"Removed {n_dups} duplicate rows ({n_dups/before_dedup*100:.1f}%)")

# Flag and remove outliers per sensor type using IQR
outlier_counts = {}
cleaned_parts = []

for sensor in ["power", "cadence", "speed"]:
    chunk = combined[combined["sensor_type"] == sensor].copy()
    vals = chunk["raw_value"].dropna()

    if len(vals) == 0:
        cleaned_parts.append(chunk)
        continue

    q1, q3 = vals.quantile(0.25), vals.quantile(0.75)
    iqr = q3 - q1
    lo, hi = q1 - 1.5 * iqr, q3 + 1.5 * iqr

    is_outlier = chunk["raw_value"].notna() & (
        (chunk["raw_value"] < lo) | (chunk["raw_value"] > hi)
    )
    outlier_counts[sensor] = int(is_outlier.sum())
    chunk = chunk[~is_outlier]
    cleaned_parts.append(chunk)

combined = pd.concat(cleaned_parts, ignore_index=True)

# Fill missing values (forward-fill within each sensor, then backfill leftovers)
missing_before = int(combined["raw_value"].isna().sum())
combined = combined.sort_values(["sensor_type", "timestamp"]).reset_index(drop=True)
combined["raw_value"] = combined.groupby("sensor_type")["raw_value"].transform(
    lambda x: x.ffill().bfill()
)
missing_after = int(combined["raw_value"].isna().sum())
combined = combined.dropna(subset=["raw_value"]).reset_index(drop=True)
combined = combined.sort_values("timestamp").reset_index(drop=True)

# Save
out_path = os.path.join(DATA_DIR, "cleaned_sensor_data.csv")
combined.to_csv(out_path, index=False)

# Summary
print(f"\nRaw rows: {total_raw} -> Cleaned rows: {len(combined)}")
print(f"Duplicates removed: {n_dups}")
print(f"Outliers removed: { {k: v for k, v in outlier_counts.items() if v > 0} }")
print(f"Missing values filled: {missing_before - missing_after} (remaining: {missing_after})")

for sensor in ["power", "cadence", "speed"]:
    vals = combined[combined["sensor_type"] == sensor]["raw_value"]
    if len(vals) > 0:
        print(f"  {sensor}: n={len(vals)}, mean={vals.mean():.1f}, std={vals.std():.1f}")

print(f"\nSaved to {out_path}")
