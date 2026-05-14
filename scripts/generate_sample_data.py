"""Generate a small synthetic e-commerce dataset."""

from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd


COUNTRIES = ["TW", "US", "JP", "SG", "DE"]
CATEGORIES = ["books", "electronics", "home", "beauty", "sports"]
STATUSES = ["paid", "pending", "cancelled", "refunded"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate toy e-commerce CSV data.")
    parser.add_argument("--rows", type=int, default=1000, help="Approximate number of orders.")
    parser.add_argument("--customers", type=int, default=200, help="Number of customers.")
    parser.add_argument("--products", type=int, default=80, help="Number of products.")
    parser.add_argument("--output-dir", default="data/sample_csv", help="CSV output directory.")
    parser.add_argument("--seed", type=int, default=42, help="Random seed.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    customers = pd.DataFrame(
        {
            "customer_id": range(1, args.customers + 1),
            "email": [f"customer{i}@example.com" for i in range(1, args.customers + 1)],
            "signup_date": pd.date_range("2025-01-01", periods=args.customers, freq="D"),
            "country": [COUNTRIES[i % len(COUNTRIES)] for i in range(args.customers)],
        }
    )

    products = pd.DataFrame(
        {
            "product_id": range(1, args.products + 1),
            "sku": [f"SKU-{i:04d}" for i in range(1, args.products + 1)],
            "product_name": [f"Product {i}" for i in range(1, args.products + 1)],
            "category": [CATEGORIES[i % len(CATEGORIES)] for i in range(args.products)],
            "unit_price": [round(8 + (i % 25) * 3.75, 2) for i in range(args.products)],
        }
    )

    orders = pd.DataFrame(
        {
            "order_id": range(1, args.rows + 1),
            "customer_id": [((i * 17) % args.customers) + 1 for i in range(args.rows)],
            "ordered_at": pd.date_range("2026-01-01", periods=args.rows, freq="h"),
            "order_status": [STATUSES[(i * 7) % len(STATUSES)] for i in range(args.rows)],
        }
    )

    item_rows: list[dict[str, int | float]] = []
    item_id = 1
    for order_id in orders["order_id"]:
        item_count = 1 + (order_id % 3)
        for offset in range(item_count):
            product_id = ((order_id + offset * 11) % args.products) + 1
            price = float(products.loc[products["product_id"] == product_id, "unit_price"].iloc[0])
            quantity = 1 + ((order_id + offset) % 4)
            item_rows.append(
                {
                    "order_item_id": item_id,
                    "order_id": int(order_id),
                    "product_id": int(product_id),
                    "quantity": quantity,
                    "unit_price": price,
                }
            )
            item_id += 1

    order_items = pd.DataFrame(item_rows)
    totals = (
        order_items.assign(line_total=order_items["quantity"] * order_items["unit_price"])
        .groupby("order_id", as_index=False)["line_total"]
        .sum()
        .rename(columns={"line_total": "total_amount"})
    )
    orders = orders.merge(totals, on="order_id")

    customers.to_csv(output_dir / "customers.csv", index=False)
    products.to_csv(output_dir / "products.csv", index=False)
    orders.to_csv(output_dir / "orders.csv", index=False)
    order_items.to_csv(output_dir / "order_items.csv", index=False)
    print(f"Wrote sample CSV files to {output_dir}")


if __name__ == "__main__":
    main()
