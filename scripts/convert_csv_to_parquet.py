"""Convert generated CSV files to Parquet."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Convert sample CSV files to Parquet.")
    parser.add_argument("--input-dir", default="data/sample_csv", help="CSV input directory.")
    parser.add_argument("--output-dir", default="data/sample_parquet", help="Parquet output directory.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    input_dir = Path(args.input_dir)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    for csv_path in sorted(input_dir.glob("*.csv")):
        df = pd.read_csv(csv_path)
        parquet_path = output_dir / f"{csv_path.stem}.parquet"
        df.to_parquet(parquet_path, index=False)
        print(f"Wrote {parquet_path}")


if __name__ == "__main__":
    main()
