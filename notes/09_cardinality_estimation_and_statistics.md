# Cardinality Estimation and Statistics

## Learning Objectives

- 理解 cardinality estimation 對 plan selection 的影響。
- 觀察 estimated rows 與 actual rows 差異。
- 知道何時需要 `ANALYZE` 或改善資料分佈建模。

## Key Concepts

- optimizer 不知道真實查詢結果，只能根據 statistics 估計。
- skew、correlation、過期統計都可能造成估計錯誤。
- 錯誤估計會影響 join order、join algorithm、scan choice。

## Practical SQL Examples

```sql
ANALYZE orders;

EXPLAIN ANALYZE
SELECT *
FROM orders
WHERE order_status = 'paid'
  AND total_amount > 500;
```

## Mini Lab

比較 `ANALYZE` 前後同一查詢的 estimated rows 與 actual rows。

## Recommended Source Materials

- PostgreSQL planner statistics: https://www.postgresql.org/docs/current/planner-stats.html
- CMU 15-445/645: https://15445.courses.cs.cmu.edu/

## Expected Deliverables

- 一張 estimate vs actual comparison table。
- 一段說明估計錯誤如何改變 plan。

## Common Mistakes

- 忽略資料偏斜。
- 在載入大量資料後忘記更新 statistics。
- 把 estimated cost 當成毫秒。

## Reflection Questions

- 哪些欄位最可能有 skew？
- 如果估計錯誤很大，你會先檢查什麼？
