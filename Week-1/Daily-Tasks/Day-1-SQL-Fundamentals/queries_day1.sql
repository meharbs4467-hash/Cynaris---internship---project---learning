-- CYNARIS SOLUTIONS
-- WEEK 1 DAY 1: SQL FUNDAMENTALS

-- Query 1: Display all records
SELECT * FROM sales;

-- Query 2: Display selected columns
SELECT customer_name, city, product
FROM sales;

-- Query 3: WHERE condition
SELECT * FROM sales
WHERE city = 'Bengaluru';

-- Query 4: AND operator
SELECT * FROM sales
WHERE city = 'Bengaluru'
AND status = 'Delivered';

-- Query 5: OR operator
SELECT * FROM sales
WHERE city = 'Bengaluru'
OR city = 'Mysuru';

-- Query 6: NOT operator
SELECT * FROM sales
WHERE NOT status = 'Delivered';

-- Query 7: LIKE operator
SELECT * FROM sales
WHERE customer_name LIKE 'A%';

-- Query 8: IN operator
SELECT * FROM sales
WHERE city IN ('Bengaluru', 'Mysuru');

-- Query 9: BETWEEN operator
SELECT * FROM sales
WHERE price BETWEEN 2000 AND 20000;

-- Query 10: IS NULL operator
SELECT * FROM sales
WHERE discount IS NULL;