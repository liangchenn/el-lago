# EXPLAIN and Query Optimization

## Learning Objectives

- 讀懂基本 query plan tree。
- 分辨 estimated cost、estimated rows、actual rows。
- 找出 scan、join、sort、aggregate bottleneck。

## Key Concepts

- optimizer 會根據統計資訊估計不同 plan 的成本。
- `EXPLAIN` 顯示計畫，`EXPLAIN ANALYZE` 會實際執行。
- 最佳化通常先確認資料粒度與 predicate，再調整 index 或 SQL。

## Practical SQL Examples

```sql
EXPLAIN ANALYZE
SELECT c.customer_id, SUM(o.total_amount) AS revenue
FROM customers AS c
JOIN orders AS o ON c.customer_id = o.customer_id
WHERE o.order_status = 'paid'
GROUP BY c.customer_id;
```

## Mini Lab

挑三個慢查詢，記錄原始 plan、改寫策略、改寫後 plan。

## Recommended Source Materials

- PostgreSQL EXPLAIN: https://www.postgresql.org/docs/current/using-explain.html
- DuckDB EXPLAIN: https://duckdb.org/docs/sql/statements/explain

## Expected Deliverables

- 三份 plan reading notes。
- 一份 query optimization checklist。

## Common Mistakes

- 只看 execution time，不看 row estimates。
- 未確認查詢語意就改寫 SQL。
- 把所有慢查詢都歸因於缺 index。

## Reflection Questions

- plan 中估計最不準的節點是哪個？
- bottleneck 是 I/O、CPU、sort、join 還是資料量本身？
