
-- 1. INNER JOIN

SELECT
    customers.customer_name,
    customers.city,
    orders.order_id,
    orders.amount
FROM customers
INNER JOIN orders
ON customers.customer_id = orders.customer_id;



-- 2. LEFT JOIN

SELECT
    customers.customer_name,
    customers.city,
    orders.order_id,
    orders.amount
FROM customers
LEFT JOIN orders
ON customers.customer_id = orders.customer_id;




-- 3. RIGHT JOIN

SELECT
    customers.customer_name,
    customers.city,
    orders.order_id,
    orders.customer_id,
    orders.amount
FROM customers
RIGHT JOIN orders
ON customers.customer_id = orders.customer_id;



-- 4. FULL OUTER JOIN

SELECT
    customers.customer_name,
    customers.city,
    orders.order_id,
    orders.customer_id,
    orders.amount
FROM customers
FULL OUTER JOIN orders
ON customers.customer_id = orders.customer_id;




-- 5. DUPLICATE ROW ANALYSIS

SELECT
    customers.customer_name,
    COUNT(orders.order_id) AS total_orders,
    SUM(orders.amount) AS total_amount
FROM customers
LEFT JOIN orders
ON customers.customer_id = orders.customer_id
GROUP BY customers.customer_id, customers.customer_name;




-- 6. SELF JOIN

SELECT
    c1.customer_name AS customer_one,
    c2.customer_name AS customer_two,
    c1.city
FROM customers c1
INNER JOIN customers c2
ON c1.city = c2.city
AND c1.customer_id < c2.customer_id;



-- 7. TABLE ALIASES

SELECT
    c.customer_name,
    c.city,
    o.order_id,
    o.amount
FROM customers AS c
INNER JOIN orders AS o
ON c.customer_id = o.customer_id;