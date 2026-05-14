EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 42
ORDER BY ordered_at DESC
LIMIT 10;

CREATE INDEX IF NOT EXISTS idx_orders_customer_ordered_at
ON orders (customer_id, ordered_at DESC);

EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 42
ORDER BY ordered_at DESC
LIMIT 10;
