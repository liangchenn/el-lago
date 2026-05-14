"""Benchmark a SQL file against DuckDB."""

from __future__ import annotations

import argparse
import time
from pathlib import Path

import duckdb


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Run a SQL file repeatedly in DuckDB.")
    parser.add_argument("sql_file", help="Path to a SQL file.")
    parser.add_argument("--runs", type=int, default=3, help="Number of benchmark runs.")
    parser.add_argument("--database", default=":memory:", help="DuckDB database path.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    sql = Path(args.sql_file).read_text(encoding="utf-8")

    with duckdb.connect(args.database) as conn:
        for run in range(1, args.runs + 1):
            start = time.perf_counter()
            conn.execute(sql).fetchall()
            elapsed = time.perf_counter() - start
            print(f"run={run} elapsed_seconds={elapsed:.4f}")


if __name__ == "__main__":
    main()
