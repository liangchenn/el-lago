# SQL Querying Basics

## Learning Objectives

- 熟悉 `SELECT`、`WHERE`、`GROUP BY`、`HAVING`、`ORDER BY`。
- 分辨 row-level filter 與 group-level filter。
- 建立可讀的查詢格式。

## Key Concepts

- SQL 的邏輯處理順序與書寫順序不同。
- `NULL` 不是空字串，也不是 0。
- aggregation 後的欄位粒度會改變。

## Practical SQL Examples

```sql
SELECT customer_id, COUNT(*) AS order_count, SUM(total_amount) AS revenue
FROM orders
WHERE order_status = 'paid'
GROUP BY customer_id
HAVING SUM(total_amount) > 100
ORDER BY revenue DESC;
```

## Mini Lab

使用 `sql/duckdb/basic_analytics.sql`，回答每位客戶的訂單數、總營收與平均客單價。

## Recommended Source Materials

- Harvard CS50 SQL official site: https://cs50.harvard.edu/sql/
- PostgreSQL SELECT docs: https://www.postgresql.org/docs/current/sql-select.html

## Expected Deliverables

- 三個查詢：filter、aggregation、top-N。
- 一段說明 `WHERE` 與 `HAVING` 差異。

## Common Mistakes

- 在 `WHERE` 使用 aggregate function。
- `SELECT *` 用在分析報告中，造成欄位意圖不清楚。
- 忘記處理 `NULL`。

## Reflection Questions

- 查詢結果的每一列代表什麼粒度？
- 如果資料量變大，哪個 filter 應該越早套用？
