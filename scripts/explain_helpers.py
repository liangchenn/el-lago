"""Small helpers for printing DuckDB EXPLAIN output."""

from __future__ import annotations

import argparse
from pathlib import Path

import duckdb


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Print DuckDB EXPLAIN or EXPLAIN ANALYZE output.")
    parser.add_argument("sql_file", help="SQL file containing one query.")
    parser.add_argument("--analyze", action="store_true", help="Run EXPLAIN ANALYZE.")
    parser.add_argument("--database", default=":memory:", help="DuckDB database path.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    query = Path(args.sql_file).read_text(encoding="utf-8").strip().rstrip(";")
    explain_prefix = "EXPLAIN ANALYZE" if args.analyze else "EXPLAIN"

    with duckdb.connect(args.database) as conn:
        rows = conn.execute(f"{explain_prefix} {query}").fetchall()
        for row in rows:
            print(row[-1])


if __name__ == "__main__":
    main()
