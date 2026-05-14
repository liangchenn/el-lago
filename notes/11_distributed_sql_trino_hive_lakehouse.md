# Distributed SQL, Trino, Hive, and Lakehouse

## Learning Objectives

- 理解 Trino coordinator、worker、connector 的角色。
- 認識 Hive metastore、external table、partition。
- 建立 lakehouse 查詢路徑的概念模型。

## Key Concepts

- Trino 是查詢引擎，不是儲存系統。
- Hive metastore 保存 table metadata。
- partition pruning 可減少需要掃描的檔案範圍。

## Practical SQL Examples

```sql
SELECT order_date, COUNT(*) AS order_count
FROM hive.analytics.orders
WHERE order_date >= DATE '2026-01-01'
GROUP BY order_date
ORDER BY order_date;
```

## Mini Lab

閱讀 `sql/trino/partition_pruning_examples.sql`，畫出 SQL 到 object storage 的查詢流程。

## Recommended Source Materials

- Trino docs: https://trino.io/docs/current/
- Hive docs: https://hive.apache.org/docs/

## Expected Deliverables

- 一張 catalog/schema/table/partition 概念圖。
- 一段解釋 predicate pushdown 與 partition pruning 的差異。

## Common Mistakes

- 以為加 partition 一定變快。
- partition granularity 過細造成 metadata overhead。
- 混淆 table format、file format、query engine。

## Reflection Questions

- 你的 partition key 是否符合常見查詢條件？
- 哪些工作應由 query engine 做，哪些應由 storage/catalog 做？
