CREATE EXTERNAL TABLE IF NOT EXISTS analytics.orders (
  order_id BIGINT,
  customer_id BIGINT,
  ordered_at TIMESTAMP,
  order_status STRING,
  total_amount DECIMAL(12, 2)
)
PARTITIONED BY (order_date DATE)
STORED AS PARQUET
LOCATION 's3://example-learning-bucket/orders/';

MSCK REPAIR TABLE analytics.orders;
