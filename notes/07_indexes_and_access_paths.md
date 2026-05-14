# Indexes and Access Paths

## Learning Objectives

- 理解 B-tree index 的常見使用情境。
- 使用 `EXPLAIN ANALYZE` 判斷 sequential scan 與 index scan。
- 認識 selectivity、covering index 與 write overhead。

## Key Concepts

- index 是額外資料結構，不是免費加速器。
- 高 selectivity predicate 較可能受益於 index。
- 多欄 index 的欄位順序會影響可用性。

## Practical SQL Examples

```sql
CREATE INDEX idx_orders_customer_ordered_at
ON orders (customer_id, ordered_at);

EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE customer_id = 42
ORDER BY ordered_at DESC;
```

## Mini Lab

在 PostgreSQL 建立三個 index，記錄查詢時間與 plan 是否改變。

## Recommended Source Materials

- PostgreSQL indexes: https://www.postgresql.org/docs/current/indexes.html
- CMU 15-445/645: https://15445.courses.cs.cmu.edu/

## Expected Deliverables

- index experiment table。
- 對每個 index 寫出「為什麼建立」與「何時不該建立」。

## Common Mistakes

- 對低選擇性欄位盲目建 index。
- 忽略 insert/update/delete 成本。
- 忘記更新 statistics。

## Reflection Questions

- 查詢 predicate 是否足夠 selective？
- index 是否支援排序或只支援 filtering？
