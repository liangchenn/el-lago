EXPLAIN ANALYZE
SELECT c.country, p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM customers AS c
JOIN orders AS o ON c.customer_id = o.customer_id
JOIN order_items AS oi ON o.order_id = oi.order_id
JOIN products AS p ON oi.product_id = p.product_id
WHERE o.order_status = 'paid'
GROUP BY c.country, p.category
ORDER BY revenue DESC;
