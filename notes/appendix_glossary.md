# Appendix Glossary

## Learning Objectives

- 建立資料庫常用名詞的快速索引。
- 用一致語言描述 query plan、schema 與 storage。

## Key Concepts

| Term | Meaning |
| --- | --- |
| Cardinality | 查詢或 operator 產生的 row 數量 |
| Selectivity | predicate 篩掉資料的程度 |
| Access Path | 資料庫讀取資料的方式，例如 sequential scan 或 index scan |
| Join Order | optimizer 選擇的 table 結合順序 |
| Predicate Pushdown | 把 filter 推到更靠近資料來源的位置 |
| Partition Pruning | 根據 partition metadata 跳過不需要的 partition |

## Practical SQL Examples

```sql
EXPLAIN
SELECT *
FROM orders
WHERE customer_id = 10;
```

## Mini Lab

選五個名詞，用自己的查詢範例解釋。

## Recommended Source Materials

- PostgreSQL glossary-like docs: https://www.postgresql.org/docs/
- DuckDB docs: https://duckdb.org/docs/

## Expected Deliverables

- 個人 glossary。
- 每個名詞至少一個 SQL 或 plan 例子。

## Common Mistakes

- 把 cost 當成時間。
- 把 partition 與 index 混為一談。
- 把 row count 與資料大小混為一談。

## Reflection Questions

- 哪些名詞你能用自己的工作經驗解釋？
- 哪些名詞需要搭配 `EXPLAIN` 才真正理解？
