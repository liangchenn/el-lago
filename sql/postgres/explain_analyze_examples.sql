EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 42
ORDER BY ordered_at DESC
LIMIT 10;

EXPLAIN ANALYZE
SELECT order_status, COUNT(*) AS order_count, SUM(total_amount) AS revenue
FROM orders
GROUP BY order_status;

EXPLAIN ANALYZE
SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items AS oi
JOIN products AS p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
