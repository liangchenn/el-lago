EXPLAIN
SELECT order_date, COUNT(*) AS order_count
FROM hive.analytics.orders
WHERE order_date BETWEEN DATE '2026-01-01' AND DATE '2026-01-31'
GROUP BY order_date
ORDER BY order_date;
