# Project 01: Beginner SQL Analytics

## Goal

用 synthetic e-commerce data 完成基本營收、訂單與客戶分析。重點是查詢正確性、結果粒度與可讀性。

## Tasks

- 產生 sample CSV。
- 用 DuckDB 查詢 order count、revenue、average order value。
- 建立一個 category revenue report。
- 寫下 `WHERE`、`GROUP BY`、`HAVING` 的使用時機。

## Suggested Commands

```bash
python scripts/generate_sample_data.py --rows 1000
duckdb -c ".read projects/01_beginner_sql_analytics/starter.sql"
```
