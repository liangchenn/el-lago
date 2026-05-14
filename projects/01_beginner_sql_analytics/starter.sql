CREATE OR REPLACE VIEW orders AS SELECT * FROM read_csv_auto('data/sample_csv/orders.csv');
CREATE OR REPLACE VIEW order_items AS SELECT * FROM read_csv_auto('data/sample_csv/order_items.csv');
CREATE OR REPLACE VIEW products AS SELECT * FROM read_csv_auto('data/sample_csv/products.csv');

SELECT order_status, COUNT(*) AS order_count, SUM(total_amount) AS revenue
FROM orders
GROUP BY order_status
ORDER BY revenue DESC;

SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM order_items AS oi
JOIN products AS p ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC;
