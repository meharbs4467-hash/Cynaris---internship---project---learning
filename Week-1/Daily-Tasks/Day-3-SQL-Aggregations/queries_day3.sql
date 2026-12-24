CREATE TABLE sales_day3 AS
SELECT
    *,
    CASE
        WHEN city IN ('Bengaluru', 'Mysuru') THEN 'South'
        ELSE 'Other'
    END AS region,
    '2026-01-01' AS order_date
FROM sales;



UPDATE sales_day3
SET order_date = CASE
    WHEN order_id BETWEEN 1 AND 3 THEN '2026-01-15'
    WHEN order_id BETWEEN 4 AND 6 THEN '2026-02-15'
    ELSE '2026-03-15'
END;



-- Query 1: Count total orders
SELECT COUNT(*) AS total_orders
FROM sales_day3;



-- Query 3: Calculate average quantity per order
SELECT AVG(quantity) AS average_quantity
FROM sales_day3;


-- Query 4: Find the maximum quantity ordered
SELECT MAX(quantity) AS maximum_quantity
FROM sales_day3;



-- Query 5: Find the minimum quantity ordered
SELECT MIN(quantity) AS minimum_quantity
FROM sales_day3;



-- Query 6: Total quantity by category
SELECT
    category,
    SUM(quantity) AS total_quantity
FROM sales_day3
GROUP BY category;



-- Query 7: Total quantity by region
SELECT
    region,
    SUM(quantity) AS total_quantity
FROM sales_day3
GROUP BY region;



-- Query 8: Total quantity by month
SELECT
    strftime('%Y-%m', order_date) AS sales_month,
    SUM(quantity) AS total_quantity
FROM sales_day3
GROUP BY sales_month
ORDER BY sales_month;




-- Query 9: Filter categories using HAVING
SELECT
    category,
    SUM(quantity) AS total_quantity
FROM sales_day3
GROUP BY category
HAVING SUM(quantity) > 5;




-- Window Function: Running total of quantity
SELECT
    order_id,
    customer_name,
    quantity,
    SUM(quantity) OVER (
        ORDER BY order_id
    ) AS running_total
FROM sales_day3;