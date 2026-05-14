# Views, CTEs, and Analytical SQL

## Learning Objectives

- 用 CTE 拆解複雜分析邏輯。
- 使用 window functions 做排名、移動平均與 cohort。
- 理解 view 的用途與限制。

## Key Concepts

- CTE 提升可讀性，但不一定提升效能。
- window function 不會把 rows collapse 成 groups。
- view 是查詢介面，不等於 materialized result。

## Practical SQL Examples

```sql
WITH daily_revenue AS (
  SELECT DATE(ordered_at) AS order_date, SUM(total_amount) AS revenue
  FROM orders
  WHERE order_status = 'paid'
  GROUP BY DATE(ordered_at)
)
SELECT
  order_date,
  revenue,
  AVG(revenue) OVER (ORDER BY order_date ROWS BETWEEN 6 PRECEDING AND CURRENT ROW) AS revenue_7d_avg
FROM daily_revenue;
```

## Mini Lab

建立一個 customer lifetime value 查詢，並用 CTE 分成 paid orders、customer summary、ranking。

## Recommended Source Materials

- PostgreSQL window functions: https://www.postgresql.org/docs/current/tutorial-window.html
- DuckDB SQL docs: https://duckdb.org/docs/sql/introduction

## Expected Deliverables

- 一個 CTE-based report。
- 一個 window function 查詢。
- 一段說明 view 與 materialized view 的差異。

## Common Mistakes

- CTE 名稱無法表達中間資料的 grain。
- 用 window function 後又誤以為資料已經聚合。
- 把 view 當成效能最佳化保證。

## Reflection Questions

- 你的 CTE 是否讓每一步的粒度更清楚？
- 哪些中間結果值得 materialize？
