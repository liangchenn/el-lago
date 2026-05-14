from __future__ import annotations

import duckdb


QUERY = """
SELECT p.category, SUM(oi.quantity * oi.unit_price) AS revenue
FROM read_parquet('data/sample_parquet/order_items.parquet') AS oi
JOIN read_parquet('data/sample_parquet/products.parquet') AS p
  ON oi.product_id = p.product_id
GROUP BY p.category
ORDER BY revenue DESC
"""


def main() -> None:
    with duckdb.connect() as conn:
        print(conn.execute(QUERY).df())


if __name__ == "__main__":
    main()
