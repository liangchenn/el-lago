# How to Use This Repo

## Learning Objectives

- 建立一條從 SQL 基礎到查詢最佳化的學習路線。
- 學會用 generated data 重跑每個練習。
- 把閱讀筆記轉成 SQL、Python、設計圖與短報告。

## Key Concepts

- 每章都要搭配一個可執行 artifact。
- DuckDB 適合快速本機練習，PostgreSQL 適合交易與索引實驗。
- `EXPLAIN` 是觀察資料庫決策的主要工具。

## Practical SQL Examples

```sql
SELECT COUNT(*) AS order_count
FROM orders;
```

## Mini Lab

1. 建立 Python virtual environment。
2. 執行 `scripts/generate_sample_data.py`。
3. 用 DuckDB 查詢 `data/sample_csv/orders.csv`。

## Recommended Source Materials

- DuckDB Docs: https://duckdb.org/docs/
- PostgreSQL Docs: https://www.postgresql.org/docs/

## Expected Deliverables

- 一份學習紀錄。
- 一個能重跑的 SQL 檔。
- 一段描述目前最不熟概念的 reflection。

## Common Mistakes

- 只看筆記但不執行查詢。
- 沒有保存查詢結果與錯誤訊息。
- 把不同資料庫的語法差異混在一起。

## Reflection Questions

- 哪些問題適合用 DuckDB 先做 local prototype？
- 哪些問題需要 PostgreSQL 的 transaction 或 indexing 行為？
