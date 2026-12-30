# Week 3 — Day 3: Excel for Analysis

## Project
EDA on the Indian Stock Market dataset using Excel-oriented business reporting.

## Files
- `analysis_workbook_final.xlsx` — formatted workbook with dashboard, quarterly summaries, ticker summaries, source preview, KPI calculations, chart, conditional formatting and Power Query M code.
- `excel_analysis_final.py` — reproducible Python script that processes the full CSV in chunks and exports quarterly summary CSVs.
- `PowerQuery_Transform.m` — Power Query M query that combines all CSV files in a folder and adds quarter, trading turnover and price-change columns.
- `indian_stocks_all_history.csv` — source dataset (keep it in the project data folder; it is large and is not duplicated here).

## Dataset and scope
The supplied source file contains 4,534,903 daily records with ticker, exchange, date, open, high, low, close and volume. The workbook calculations cover 2,361 tickers and 21 calendar quarters.

## Metrics
- **Trading turnover** = closing price × volume, summed across trading days. This is a turnover proxy, not company revenue.
- **Price change %** = (quarter closing price − quarter opening price) / quarter opening price × 100.
- **Quarter growth %** = current quarter closing price compared with the previous available quarter closing price for the same ticker and exchange.
- **Average close** = average of daily closing prices for the ticker, exchange and quarter.
- **Profit margin** is not calculated because the source does not contain revenue, cost or profit fields.

## Workbook contents
- Dashboard: ticker selector, KPI formulas and quarterly closing-price chart.
- Quarterly by Ticker: ticker/exchange/quarter metrics for all available groups.
- Quarterly Summary: market-wide quarterly summary.
- Ticker Summary: overall ticker-level summary.
- Data Preview: first 500 source records with a derived Quarter field.
- Power Query M: folder-based M query.
- Methodology: definitions and limitations.

## Power Query
The M query is provided in `PowerQuery_Transform.m` and on the workbook's `Power Query M` sheet. In Excel, use **Data → Get Data → From Other Sources → Blank Query → Advanced Editor**, replace the placeholder `FolderPath` with the folder containing the CSV files, paste the M code, then choose **Close & Load**. The query combines every CSV in that folder.

## Important implementation note
The workbook includes precomputed PivotTable-style summary tables and a dynamic dashboard chart. Native Excel PivotTable objects and native slicer objects are not embedded in this generated workbook. The Power Query M pipeline is supplied as a ready-to-use query script but must be loaded once in Excel to create a live refreshable query. Do not describe these native objects as already configured until loaded in Excel.

## Rebuild summary outputs
Run from the folder containing the dataset and script:
```bash
python excel_analysis_final.py indian_stocks_all_history.csv
```
This creates the `outputs` folder with three summary CSV files.
