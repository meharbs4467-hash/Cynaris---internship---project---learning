# Week 3 — Day 2: DAX Basics (supporting dataset check)
# This Python file checks the stock dataset fields and creates a simple
# daily price-change percentage for comparison with the Power BI DAX column.
# DAX formulas themselves must be created in Power BI Desktop.

import pandas as pd
from pathlib import Path

DATA_FILE = Path("indian_stocks_all_history.csv")

if not DATA_FILE.exists():
    raise FileNotFoundError(
        "Place indian_stocks_all_history.csv in this folder, "
        "or update DATA_FILE to its correct location."
    )

df = pd.read_csv(DATA_FILE, nrows=100_000)

required = ["ticker", "exchange", "date", "open", "close", "volume"]
missing = [col for col in required if col not in df.columns]
if missing:
    raise ValueError(f"Missing expected columns: {missing}")

df["date"] = pd.to_datetime(df["date"], errors="coerce")
for col in ["open", "close", "volume"]:
    df[col] = pd.to_numeric(df[col], errors="coerce")

df["daily_price_change_pct"] = (
    (df["close"] - df["open"]) / df["open"].replace(0, pd.NA) * 100
)

print("Dataset shape:", df.shape)
print("\nRequired columns checked:", required)
print("\nRows by exchange:")
print(df["exchange"].value_counts(dropna=False))
print("\nDaily price change percentage (sample):")
print(df[["ticker", "date", "open", "close", "daily_price_change_pct"]].head())
print("\nTotal trading volume in loaded sample:", df["volume"].sum())
