CREATE TABLE raw_orders (
  order_id INTEGER,
  customer_email TEXT,
  customer_country TEXT,
  product_sku TEXT,
  product_name TEXT,
  category TEXT,
  quantity INTEGER,
  unit_price NUMERIC(10, 2),
  ordered_at TIMESTAMP
);

-- Refactor this raw table into normalized tables.
