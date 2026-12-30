# Week 3 — Day 2: DAX Basics
**Project:** EDA on Indian Stock Market Dataset  
**Dataset:** `indian_stocks_all_history.csv`

## Objective
Use DAX in Power BI to create measures and calculated columns for stock-market reporting.

> Replace `'Stocks'` below with the exact table name in Power BI if your table has a different name. The column names assume the dataset fields are `ticker`, `exchange`, `date`, `open`, `high`, `low`, `close`, and `volume`.

## 1. Total Trading Volume — Measure
```dax
Total Trading Volume =
SUM('Stocks'[volume])
```
Adds the volume values and responds dynamically to report filters.

## 2. NSE Trading Volume — CALCULATE Measure
```dax
NSE Trading Volume =
CALCULATE(
    [Total Trading Volume],
    'Stocks'[exchange] = "NSE"
)
```
`CALCULATE()` evaluates an expression in a modified filter context. This measure calculates volume for NSE rows.

## 3. Year-to-Date Trading Volume — Measure
First create a proper calendar table:
```dax
Calendar =
CALENDAR(
    MIN('Stocks'[date]),
    MAX('Stocks'[date])
)
```
Mark `Calendar` as the date table using `Calendar[Date]`, and create a relationship from `Calendar[Date]` to `Stocks[date]`. Ensure both columns are Date type.
```dax
YTD Trading Volume =
CALCULATE(
    [Total Trading Volume],
    DATESYTD('Calendar'[Date])
)
```
This returns cumulative trading volume from the start of the year to the dates in the current filter context.

## 4. Running Total — Calculated Column using EARLIER
```dax
Running Volume =
CALCULATE(
    SUM('Stocks'[volume]),
    FILTER(
        'Stocks',
        'Stocks'[ticker] = EARLIER('Stocks'[ticker])
            && 'Stocks'[date] <= EARLIER('Stocks'[date])
    )
)
```
This calculates cumulative volume for each ticker up to the current row's date. If multiple rows exist for the same ticker and date, they are included together. `EARLIER()` refers to the outer row context. For large datasets, a measure or Power Query approach may be more efficient.

## 5. Daily Price Change % — Calculated Column
```dax
Daily Price Change % =
DIVIDE(
    'Stocks'[close] - 'Stocks'[open],
    'Stocks'[open],
    0
) * 100
```
Calculates the percentage difference between the closing and opening price for each row. `DIVIDE()` safely handles a zero or blank denominator.

## Profit margin note
A true profit margin cannot be calculated from this dataset because it contains stock price and trading-volume fields, not company revenue and costs. Daily Price Change % is used as a relevant alternative and must not be labelled as profit margin.

## Row context, filter context and context transition
- **Row context:** The current row being evaluated, commonly used by calculated columns.
- **Filter context:** The rows included after filters, slicers, visual selections and DAX filter expressions are applied.
- **Context transition:** `CALCULATE()` can convert an existing row context into an equivalent filter context. This is important when an expression is evaluated row by row.

## Measures vs calculated columns
- A **measure** is evaluated when a visual queries it and changes with filter context. Example: Total Trading Volume.
- A **calculated column** is evaluated for each row during data refresh and stored in the model. Example: Daily Price Change %.

## Validation checklist
1. Confirm the table and field names match the model.
2. Confirm `date` is Date type and `volume`, `open`, and `close` are numeric.
3. Create and mark the Calendar date table and relationship before using the YTD measure.
4. Add measures to Card visuals and test exchange/ticker/date slicers.
5. Check the running total by ticker and date.
6. Save the PBIX file after adding the formulas.

## Viva answers
**1. What is the difference between a measure and a calculated column?**  
A measure is calculated dynamically based on the filter context of a report visual. A calculated column is calculated for each row during refresh and stored in the model.

**2. How does CALCULATE() work?**  
`CALCULATE()` evaluates an expression after modifying the filter context. For example, it can calculate total volume only for NSE rows.

**3. What are row context and filter context?**  
Row context means the current row being evaluated. Filter context means the set of rows remaining after filters and slicers are applied.

## CIA learning reflection
DAX measures are useful for interactive reporting because they recalculate when users change filters. Common financial-reporting functions include `SUM`, `CALCULATE`, `DIVIDE`, time-intelligence functions such as `DATESYTD`, and iterator functions such as `SUMX`. These functions support reporting on totals, ratios and period-to-date performance.
