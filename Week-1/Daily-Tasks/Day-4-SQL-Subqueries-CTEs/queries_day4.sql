-- =====================================================================
-- Week 1 | Day 4 : SQL Subqueries & CTEs
-- Database : same SQLite database as Day 3 (uses the sales_day3 table
--            created in queries_day3.sql: order_id, customer_name,
--            city, category, quantity, region, order_date)
-- Objective: correlated subqueries and CTEs for multi-step analysis
-- =====================================================================


-- ---------------------------------------------------------------------
-- TASK 1: Non-correlated subquery -> above-average orders
-- The inner query runs ONCE and returns one value (average quantity).
-- ---------------------------------------------------------------------
SELECT order_id, customer_name, category, region, quantity
FROM   sales_day3
WHERE  quantity > (SELECT AVG(quantity) FROM sales_day3)
ORDER  BY quantity DESC;



-- ---------------------------------------------------------------------
-- TASK 2: Correlated subquery -> top order (top performer) per region
-- The inner query uses s_outer.region, so it re-runs for EACH outer row:
-- "is this order the largest in MY region?"
-- ---------------------------------------------------------------------
SELECT s_outer.region, s_outer.order_id, s_outer.customer_name, s_outer.quantity
FROM   sales_day3 AS s_outer
WHERE  s_outer.quantity = (
           SELECT MAX(s_inner.quantity)
           FROM   sales_day3 AS s_inner
           WHERE  s_inner.region = s_outer.region   -- correlation
       )
ORDER  BY s_outer.region;



-- ---------------------------------------------------------------------
-- TASK 3: Rewrite a nested subquery as a CTE (WITH clause)
-- Goal: categories whose total quantity is above the average category total
-- ---------------------------------------------------------------------

-- 3a. BEFORE: nested subqueries
SELECT category, total_quantity
FROM (
    SELECT category, SUM(quantity) AS total_quantity
    FROM   sales_day3
    GROUP  BY category
) AS category_totals
WHERE total_quantity > (
    SELECT AVG(total_quantity)
    FROM (
        SELECT SUM(quantity) AS total_quantity
        FROM   sales_day3
        GROUP  BY category
    )
)
ORDER BY total_quantity DESC;

-- 3b. AFTER: same logic with a CTE (written once, reused)
WITH category_totals AS (
    SELECT category, SUM(quantity) AS total_quantity
    FROM   sales_day3
    GROUP  BY category
)
SELECT category, total_quantity
FROM   category_totals
WHERE  total_quantity > (SELECT AVG(total_quantity) FROM category_totals)
ORDER  BY total_quantity DESC;



-- ---------------------------------------------------------------------
-- TASK 4: Chain 2 CTEs in a single query
-- CTE 1 (region_totals) : total quantity + order count per region
-- CTE 2 (region_share)  : builds on CTE 1, adds % share of all quantity
-- ---------------------------------------------------------------------
WITH region_totals AS (
    SELECT region,
           SUM(quantity) AS total_quantity,
           COUNT(*)      AS order_count
    FROM   sales_day3
    GROUP  BY region
),
region_share AS (
    SELECT region,
           total_quantity,
           order_count,
           ROUND(100.0 * total_quantity / (SELECT SUM(total_quantity) FROM region_totals), 2)
               AS pct_of_total
    FROM   region_totals
)
SELECT region, total_quantity, order_count, pct_of_total
FROM   region_share
ORDER  BY total_quantity DESC;
