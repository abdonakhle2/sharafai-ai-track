-- Exercise 2 — Optimized SQL Query & Indexing Strategy (MySQL 8.0+)
-- Target: orders (~5,000,000 rows), customers

-- 1. Recommended Composite Indexes
-- Composite index on customers(city, id) enables an Index-Only Scan (Covering Index)
-- when filtering by city = 'Damascus' and joining on id.
CREATE INDEX idx_customers_city_id ON customers (city, id);

-- Composite index on orders(created_at, customer_id, total) supports the Sargable
-- date-range scan and covers join/sort columns, or (customer_id, created_at, total)
-- if Damascus represents a small selective subset of customers.
CREATE INDEX idx_orders_customer_created_total ON orders (customer_id, created_at, total);
CREATE INDEX idx_orders_created_customer_total ON orders (created_at, customer_id, total);

-- 2. Optimized Query
SELECT 
    o.id,
    o.customer_id,
    c.name AS customer_name,
    o.total,
    o.created_at
FROM orders o
INNER JOIN customers c 
    ON o.customer_id = c.id
WHERE c.city = 'Damascus'
  AND o.created_at >= '2025-01-01 00:00:00'
  AND o.created_at <  '2026-01-01 00:00:00'
ORDER BY o.total DESC;

/*
Why this is dramatically faster:
1. Sargable Date Range (>= and < instead of YEAR(created_at)): Applying YEAR() on a column forces MySQL to evaluate the function on all 5 million rows, disabling B-Tree index usage (Full Table Scan). A half-open interval allows an immediate Index Range Scan.
2. INNER JOIN with Covering Index instead of IN (Subquery): Replacing IN (...) with an explicit INNER JOIN lets the MySQL optimizer choose the optimal join order (starting from filtered Damascus customers via idx_customers_city_id) and avoid subquery materialization overhead.
3. Explicit Column Projection instead of SELECT *: Selecting only required columns reduces disk I/O, network payload, and memory usage in the sort buffer during ORDER BY total DESC.
*/
