EXPLAIN
SELECT customer_id, SUM(total_amount) AS revenue
FROM read_parquet('data/sample_parquet/orders.parquet')
WHERE order_status = 'paid'
GROUP BY customer_id;

EXPLAIN ANALYZE
SELECT p.category, SUM(oi.quantity) AS units
FROM read_parquet('data/sample_parquet/order_items.parquet') AS oi
JOIN read_parquet('data/sample_parquet/products.parquet') AS p
  ON oi.product_id = p.product_id
GROUP BY p.category;
