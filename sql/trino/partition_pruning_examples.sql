EXPLAIN
SELECT order_date, COUNT(*) AS order_count
FROM hive.analytics.orders
WHERE order_date >= DATE '2026-01-01'
  AND order_date < DATE '2026-02-01'
GROUP BY order_date;

EXPLAIN
SELECT customer_id, SUM(total_amount) AS revenue
FROM hive.analytics.orders
WHERE order_date = DATE '2026-01-15'
GROUP BY customer_id;
