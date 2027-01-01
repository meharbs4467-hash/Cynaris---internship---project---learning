# Retail Sales KPI Framework

## Business domain and objective
**Domain:** Retail sales analytics.  
**Objective:** Monitor revenue, profitability, order activity, order value and sales mix so managers can identify performance changes and take action.

**Dataset:** `retail_sales_dataset.csv` — 420 illustrative synthetic order records dated 1 January–31 December 2026. This is not real company data.

## Ten KPI definitions

| # | KPI | Formula | Owner | Frequency | Target / target-setting rule | Indicator |
|---:|---|---|---|---|---|---|
| 1 | Total sales revenue | Sum of `sales` | Sales Manager | Daily / monthly | Meet or exceed approved monthly sales budget | Lagging |
| 2 | Gross profit | Sum of `profit` | Finance Manager | Monthly | Meet or exceed monthly profit plan | Lagging |
| 3 | Profit margin (%) | Gross profit ÷ sales revenue × 100 | Finance Manager | Monthly | At least 25% (illustrative threshold) | Lagging |
| 4 | Number of orders | Distinct count of `order_id` | Operations Manager | Daily / monthly | Meet monthly order-volume plan | Lagging |
| 5 | Average order value | Sales revenue ÷ distinct orders | Sales Manager | Weekly / monthly | Improve by 5% against prior month (illustrative) | Lagging |
| 6 | Units sold | Sum of `quantity` | Inventory Manager | Daily / weekly | Meet demand plan while avoiding excess stock | Lagging |
| 7 | Sales growth (%) | (Current-month sales − previous-month sales) ÷ previous-month sales × 100 | Sales Manager | Monthly | Positive month-on-month growth, interpreted with seasonality | Lagging |
| 8 | Discount rate (%) | Discount value ÷ pre-discount value × 100 | Pricing Manager | Weekly / monthly | Keep within approved promotion budget | Leading |
| 9 | Category sales mix (%) | Category sales ÷ total sales × 100 | Category Manager | Monthly | Compare with category plan; investigate material shifts | Leading |
| 10 | Regional sales contribution (%) | Region sales ÷ total sales × 100 | Regional Sales Manager | Monthly | Compare each region with its assigned sales plan | Leading |

## Leading vs lagging indicators
Leading indicators in this framework are discount rate, category sales mix and regional sales contribution. They can signal changes in pricing, merchandising and regional focus that may influence future results. Lagging indicators report outcomes already achieved: sales, profit, margin, orders, average order value, units sold and sales growth. Classification depends on how the business uses the measure.

## Target-setting and SMART
Targets should be agreed with business owners using historical performance, budgets, capacity, seasonality and strategy. A target should be specific, measurable, achievable, relevant and time-bound (SMART). The 25% margin and 5% AOV improvement examples are illustrative planning thresholds, not universal benchmarks.

## Data limitations
The dataset has order-level sales and profit values, but no customer ID, returns, inventory, marketing spend or approved targets. Customer retention, stockout rate, return rate and customer acquisition cost cannot be calculated reliably.
