"""Load generated CSV data into PostgreSQL."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd
from sqlalchemy import create_engine, text


TABLES = ["customers", "products", "orders", "order_items"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Create schema and load sample CSVs into PostgreSQL.")
    parser.add_argument("--dsn", default="postgresql+psycopg2://learning:learning@localhost:5432/learning")
    parser.add_argument("--data-dir", default="data/sample_csv")
    parser.add_argument("--schema-file", default="sql/postgres/schema_orders.sql")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    engine = create_engine(args.dsn)
    schema_sql = Path(args.schema_file).read_text(encoding="utf-8")

    with engine.begin() as conn:
        conn.execute(text(schema_sql))
        for table in reversed(TABLES):
            conn.execute(text(f"TRUNCATE TABLE {table} RESTART IDENTITY CASCADE"))

    for table in TABLES:
        csv_path = Path(args.data_dir) / f"{table}.csv"
        df = pd.read_csv(csv_path)
        df.to_sql(table, engine, if_exists="append", index=False, method="multi")
        print(f"Loaded {len(df)} rows into {table}")


if __name__ == "__main__":
    main()
