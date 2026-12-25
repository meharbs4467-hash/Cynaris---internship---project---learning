# Data Cleaning Log: Week 2 Day 4

Source file: `bengaluru_sales.csv`

## Before and after

| Measure | Before | After |
|---|---|---|
| Rows | 4 | 4 |
| Columns | 9 | 9 |
| Missing values | 1 | 0 |
| Duplicate rows | 0 | 0 |

## Missing values before cleaning

| Column | Missing |
|---|---|
| order_id | 0 |
| customer_name | 0 |
| city | 0 |
| product | 0 |
| category | 0 |
| quantity | 0 |
| price | 0 |
| status | 0 |
| discount | 1 |

## Cleaning decisions

- Removed 0 duplicate rows.
- `discount`: filled 1 values with the median (skewed) 10.00.
- Outlier capping skipped: 4 rows are too few for a reliable IQR.

## Limitations

- IQR capping can hide real events such as price spikes; `had_outlier` marks the affected rows.
- Each column is capped separately, so related columns (e.g. High and Low) should be re-checked.
