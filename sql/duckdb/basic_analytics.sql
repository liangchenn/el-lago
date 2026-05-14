-- Run with: duckdb -c ".read sql/duckdb/basic_analytics.sql"
CREATE OR REPLACE VIEW customers AS SELECT * FROM read_csv_auto('data/sample_csv/customers.csv');
CREATE OR REPLACE VIEW orders AS SELECT * FROM read_csv_auto('data/sample_csv/orders.csv');
CREATE OR REPLACE VIEW order_items AS SELECT * FROM read_csv_auto('data/sample_csv/order_items.csv');
CREATE OR REPLACE VIEW products AS SELECT * FROM read_csv_auto('data/sample_csv/products.csv');

SELECT order_status, COUNT(*) AS order_count, SUM(total_amount) AS revenue
FROM orders
GROUP BY order_status
ORDER BY revenue DESC;

SELECT c.customer_id, c.email, COUNT(o.order_id) AS order_count, SUM(o.total_amount) AS revenue
FROM customers AS c
LEFT JOIN orders AS o ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.email
ORDER BY revenue DESC NULLS LAST
LIMIT 20;

SELECT p.category, SUM(oi.quantity * oi.unit_price) AS item_revenue
FROM order_items AS oi
JOIN products AS p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY item_revenue DESC;
