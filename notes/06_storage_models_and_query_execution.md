# Storage Models and Query Execution

## Learning Objectives

- 理解 row store 與 column store 的差異。
- 認識 scan、filter、project、join、aggregate operators。
- 建立從 SQL 到 execution pipeline 的心智模型。

## Key Concepts

- OLTP 常偏好 row-oriented storage。
- OLAP 常偏好 columnar storage 與 compression。
- query execution 是 operators 之間傳遞資料的過程。

## Practical SQL Examples

```sql
EXPLAIN
SELECT product_id, SUM(quantity) AS units
FROM order_items
GROUP BY product_id;
```

## Mini Lab

在 DuckDB 查 CSV 與 Parquet，觀察 `EXPLAIN` 中 scan operator 的差異。

## Recommended Source Materials

- CMU 15-445/645: https://15445.courses.cs.cmu.edu/
- DuckDB internals overview: https://duckdb.org/docs/internals/overview

## Expected Deliverables

- row store vs column store 比較表。
- 一份 operator pipeline 解讀。

## Common Mistakes

- 以為 SQL 寫法就是實際執行順序。
- 忽略 projection 對 columnar scan 的影響。
- 把 storage format 與 query engine 混為一談。

## Reflection Questions

- 你的查詢需要讀很多 row 還是很多 column？
- 哪些 operator 最可能是 bottleneck？
