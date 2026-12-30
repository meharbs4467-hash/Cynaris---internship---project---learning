"""
Week 3 Day 3 — Excel for Analysis
Project: EDA on Indian Stock Market Dataset

Usage:
    python excel_analysis.py "indian_stocks_all_history.csv"

The script reads the source CSV in chunks, derives quarterly metrics, and writes:
    outputs/quarterly_by_ticker.csv
    outputs/quarterly_summary.csv
    outputs/ticker_summary.csv

The companion Excel workbook contains the formatted reporting views.
"""
from pathlib import Path
import sys
import pandas as pd

def main():
    source = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("indian_stocks_all_history.csv")
    if not source.exists():
        raise FileNotFoundError(f"Dataset not found: {source.resolve()}")

    partials = []
    total_rows = 0
    for chunk in pd.read_csv(source, chunksize=200_000, parse_dates=["date"]):
        total_rows += len(chunk)
        chunk = chunk.sort_values("date").copy()
        chunk["quarter"] = chunk["date"].dt.to_period("Q").astype(str)
        chunk["turnover"] = chunk["close"] * chunk["volume"]
        chunk["daily_change_pct"] = (chunk["close"] - chunk["open"]) / chunk["open"] * 100

        grouped = chunk.groupby(["ticker", "exchange", "quarter"], as_index=False).agg(
            sum_close=("close", "sum"),
            sum_daily_change=("daily_change_pct", "sum"),
            trading_days=("close", "size"),
            total_volume=("volume", "sum"),
            trading_turnover=("turnover", "sum"),
            quarter_high=("high", "max"),
            quarter_low=("low", "min"),
            first_date=("date", "min"),
            last_date=("date", "max"),
        )
        first = chunk.drop_duplicates(["ticker", "exchange", "quarter"], keep="first")[
            ["ticker", "exchange", "quarter", "open"]
        ]
        last = chunk.drop_duplicates(["ticker", "exchange", "quarter"], keep="last")[
            ["ticker", "exchange", "quarter", "close"]
        ]
        grouped = grouped.merge(first, on=["ticker", "exchange", "quarter"])
        grouped = grouped.merge(last, on=["ticker", "exchange", "quarter"])
        partials.append(grouped)

    all_parts = pd.concat(partials, ignore_index=True)
    quarterly = all_parts.groupby(["ticker", "exchange", "quarter"], as_index=False).agg(
        sum_close=("sum_close", "sum"),
        sum_daily_change=("sum_daily_change", "sum"),
        trading_days=("trading_days", "sum"),
        total_volume=("total_volume", "sum"),
        trading_turnover=("trading_turnover", "sum"),
        quarter_high=("quarter_high", "max"),
        quarter_low=("quarter_low", "min"),
        first_date=("first_date", "min"),
        last_date=("last_date", "max"),
    )
    firsts = all_parts.sort_values("first_date").drop_duplicates(
        ["ticker", "exchange", "quarter"], keep="first"
    )[["ticker", "exchange", "quarter", "open"]]
    lasts = all_parts.sort_values("last_date").drop_duplicates(
        ["ticker", "exchange", "quarter"], keep="last"
    )[["ticker", "exchange", "quarter", "close"]]
    quarterly = quarterly.merge(firsts, on=["ticker", "exchange", "quarter"])
    quarterly = quarterly.merge(lasts, on=["ticker", "exchange", "quarter"])
    quarterly["avg_close"] = quarterly["sum_close"] / quarterly["trading_days"]
    quarterly["avg_daily_price_change_pct"] = quarterly["sum_daily_change"] / quarterly["trading_days"]
    quarterly = quarterly.sort_values(["ticker", "exchange", "quarter"])
    quarterly["price_change_pct"] = (quarterly["close"] - quarterly["open"]) / quarterly["open"] * 100
    quarterly["quarter_growth_pct"] = quarterly.groupby(["ticker", "exchange"])["close"].pct_change() * 100

    qbt = quarterly[[
        "ticker", "exchange", "quarter", "trading_days", "avg_close", "open", "close",
        "price_change_pct", "quarter_growth_pct", "total_volume", "trading_turnover",
        "quarter_high", "quarter_low", "avg_daily_price_change_pct"
    ]].copy()

    qsum = quarterly.groupby("quarter", as_index=False).agg(
        ticker_quarter_records=("ticker", "size"),
        avg_close=("avg_close", "mean"),
        total_volume=("total_volume", "sum"),
        trading_turnover=("trading_turnover", "sum"),
        average_price_change_pct=("price_change_pct", "mean"),
        average_quarter_growth_pct=("quarter_growth_pct", "mean"),
    )
    tsum = quarterly.groupby(["ticker", "exchange"], as_index=False).agg(
        quarters_available=("quarter", "nunique"),
        avg_close=("avg_close", "mean"),
        latest_quarter_close=("close", "last"),
        total_volume=("total_volume", "sum"),
        trading_turnover=("trading_turnover", "sum"),
        average_price_change_pct=("price_change_pct", "mean"),
    )

    output = Path("outputs")
    output.mkdir(exist_ok=True)
    qbt.to_csv(output / "quarterly_by_ticker.csv", index=False)
    qsum.to_csv(output / "quarterly_summary.csv", index=False)
    tsum.to_csv(output / "ticker_summary.csv", index=False)
    print(f"Processed {total_rows:,} daily records.")
    print(f"Created {len(qbt):,} ticker-quarter records for {qbt['ticker'].nunique():,} tickers.")
    print(f"Summary files saved in: {output.resolve()}")

if __name__ == "__main__":
    main()
