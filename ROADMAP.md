# ROADMAP

這份路線圖把 SQL 實務、資料庫設計、查詢最佳化與分散式分析系統放在同一條學習線上。每週都要產出可檢查的成果，而不是只看完筆記。

## 10-Week Compressed Path

| Week | Focus | Deliverable |
| --- | --- | --- |
| 1 | SQL querying basics + joins | `sql/duckdb/basic_analytics.sql` 的查詢結果摘要 |
| 2 | Relational model + normalization | e-commerce ERD 與 key 說明 |
| 3 | Constraints + transactions | PostgreSQL schema 與約束測試 |
| 4 | CTEs, views, analytical SQL | 一份營收分析查詢 |
| 5 | Storage and execution models | row store、column store 比較短文 |
| 6 | Indexes and access paths | index 前後的 `EXPLAIN ANALYZE` 比較 |
| 7 | Query optimization and statistics | 三個 plan 的 bottleneck 註解 |
| 8 | DuckDB + Parquet | local OLAP project |
| 9 | Trino/Hive/lakehouse | 分散式查詢路徑概念圖 |
| 10 | MongoDB comparison | relational vs document final memo |

## 12-Week Full Path

| Week | Notes | Deliverable |
| --- | --- | --- |
| 1 | `01_sql_querying_basics` | 基本查詢與聚合練習 |
| 2 | `02_relational_model_and_joins` | join correctness checklist |
| 3 | `03_schema_design_and_normalization` | normalized schema proposal |
| 4 | `04_writing_data_constraints_transactions` | constraint and transaction demo |
| 5 | `05_views_ctes_and_analytical_sql` | analytical SQL report |
| 6 | `06_storage_models_and_query_execution` | execution pipeline summary |
| 7 | `07_indexes_and_access_paths` | index experiment |
| 8 | `08_explain_and_query_optimization` | query plan reading log |
| 9 | `09_cardinality_estimation_and_statistics` | estimate vs actual table |
| 10 | `10_duckdb_parquet_and_local_olap` | Parquet analytics lab |
| 11 | `11_distributed_sql_trino_hive_lakehouse` | Trino/Hive conceptual lab |
| 12 | `12_mongodb_document_database_comparison` | comparison project |

## Topic Mapping

| Repo Chapter | CS50 SQL Topic | CMU 15-445/645 Topic | Practical Skill |
| --- | --- | --- | --- |
| 01 | Querying | SQL operators | 寫出可讀且可驗證的查詢 |
| 02 | Relating | Relational model | 判斷 join 粒度與 key |
| 03 | Designing | Schema design | normal forms、entity modeling |
| 04 | Writing | Transactions, recovery concepts | 約束資料品質與一致性 |
| 05 | Viewing | Query processing | CTE、view、window functions |
| 06 | Scaling concepts | Storage, execution | row/column layout 與 operator pipeline |
| 07 | Indexing | Indexes | B-tree、access path、selectivity |
| 08 | Optimizing | Query optimization | `EXPLAIN`、join order、cost model |
| 09 | Statistics | Cardinality estimation | 統計資訊如何影響 plan |
| 10 | Local analytics | Column stores | DuckDB、Parquet、本機 OLAP |
| 11 | Distributed SQL | Distributed query processing | Trino、Hive、partition pruning |
| 12 | Document models | NoSQL comparison | MongoDB 與 relational trade-offs |

## Weekly Deliverables

每週至少提交：

- 一個可重跑的 SQL 或 Python 檔。
- 一段 200-400 字的繁體中文解釋。
- 一個錯誤案例或常見陷阱。
- 一個可驗證的查詢結果、執行計畫或資料模型圖。
