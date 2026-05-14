# DuckDB, Parquet, and Local OLAP

## Learning Objectives

- 用 DuckDB 直接查詢 CSV 與 Parquet。
- 理解 Parquet 的 columnar 儲存與 predicate pushdown。
- 建立 local analytics workflow。

## Key Concepts

- DuckDB 可嵌入 Python，也可用 SQL CLI。
- Parquet 適合 analytical read-heavy workload。
- column pruning 讓只讀少數欄位的查詢更有效率。

## Practical SQL Examples

```sql
SELECT category, SUM(quantity * unit_price) AS revenue
FROM read_parquet('data/sample_parquet/order_items.parquet') AS oi
JOIN read_parquet('data/sample_parquet/products.parquet') AS p
  ON oi.product_id = p.product_id
GROUP BY category
ORDER BY revenue DESC;
```

## Mini Lab

用 `scripts/convert_csv_to_parquet.py` 轉檔，並比較 CSV 與 Parquet 查詢時間。

## Recommended Source Materials

- DuckDB Parquet docs: https://duckdb.org/docs/data/parquet/overview
- Apache Parquet format: https://parquet.apache.org/docs/

## Expected Deliverables

- CSV vs Parquet benchmark。
- 一個 category revenue report。

## Common Mistakes

- 把 Parquet 當成資料庫，忘記它是檔案格式。
- 沒有控制 benchmark 的資料量與重跑次數。
- 用 `SELECT *` 測試 columnar format。

## Reflection Questions

- 哪些查詢最能受益於 Parquet？
- local OLAP 何時足夠，何時需要 distributed query engine？
