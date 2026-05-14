CREATE INDEX IF NOT EXISTS idx_orders_customer_ordered_at
ON orders (customer_id, ordered_at DESC);

CREATE INDEX IF NOT EXISTS idx_orders_status_ordered_at
ON orders (order_status, ordered_at);

CREATE INDEX IF NOT EXISTS idx_order_items_product
ON order_items (product_id);

ANALYZE customers;
ANALYZE orders;
ANALYZE order_items;
ANALYZE products;
