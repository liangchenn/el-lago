SELECT category, SUM(quantity * unit_price) AS revenue
FROM read_parquet('data/sample_parquet/order_items.parquet') AS oi
JOIN read_parquet('data/sample_parquet/products.parquet') AS p
  ON oi.product_id = p.product_id
GROUP BY category
ORDER BY revenue DESC;

SELECT DATE_TRUNC('month', ordered_at) AS order_month, SUM(total_amount) AS revenue
FROM read_parquet('data/sample_parquet/orders.parquet')
WHERE order_status = 'paid'
GROUP BY order_month
ORDER BY order_month;
