# SQL Query Optimization and Database Learning for Data Analysts and Data Engineers

本 repo 是一套公開學習材料，目標是幫助會寫 Python、R、SQL 的資料分析師、資料工程師與統計背景學生，系統化學習 SQL、關聯式資料庫設計、查詢最佳化、資料庫內部原理，以及現代分散式分析系統。

## Target Learner

- 已經能寫基本 `SELECT`、`JOIN`、`GROUP BY` 的學習者。
- 想從「查得到資料」進階到「查得正確、可維護、可解釋、有效率」的人。
- 需要在 DuckDB、PostgreSQL、Trino/Hive、MongoDB 等系統間建立比較框架的人。

## Prerequisites

- Python 3.11+
- 基本命令列操作
- SQL 基礎語法
- Docker Desktop 或相容的 Docker runtime

## Database Systems Used and Why

| System | 用途 | 學習重點 |
| --- | --- | --- |
| DuckDB | 本機 OLAP 與 Parquet 分析 | columnar execution、向量化、檔案式分析 |
| PostgreSQL | 交易型關聯式資料庫 | schema design、indexes、`EXPLAIN ANALYZE` |
| Trino | 分散式 SQL 查詢引擎 | connector、partition pruning、lakehouse 查詢 |
| Hive | 資料湖表格與 metastore 概念 | external table、partition、catalog |
| MongoDB | 文件資料庫對照組 | document model、aggregation pipeline、反正規化 |

## 12-Week Roadmap

| Week | Topic | Main Files | Deliverable |
| --- | --- | --- | --- |
| 1 | SQL basics | `notes/01_sql_querying_basics.md` | 完成基本查詢 notebook 或 SQL 檔 |
| 2 | Relational model and joins | `notes/02_relational_model_and_joins.md` | 解釋 inner/outer join 結果差異 |
| 3 | Schema design | `notes/03_schema_design_and_normalization.md` | 設計 e-commerce ERD |
| 4 | Constraints and transactions | `notes/04_writing_data_constraints_transactions.md` | 實作 primary/foreign/check constraints |
| 5 | Analytical SQL | `notes/05_views_ctes_and_analytical_sql.md` | 完成 cohort 或 revenue 報表 |
| 6 | Storage and execution | `notes/06_storage_models_and_query_execution.md` | 比較 row vs column 思維 |
| 7 | Indexes | `notes/07_indexes_and_access_paths.md` | 建立並評估 indexes |
| 8 | EXPLAIN and optimization | `notes/08_explain_and_query_optimization.md` | 解讀三個 query plans |
| 9 | Cardinality and statistics | `notes/09_cardinality_estimation_and_statistics.md` | 記錄估計值與實際值差異 |
| 10 | DuckDB and Parquet | `notes/10_duckdb_parquet_and_local_olap.md` | 查詢 Parquet sample data |
| 11 | Trino, Hive, lakehouse | `notes/11_distributed_sql_trino_hive_lakehouse.md` | 描述 catalog/schema/table 查詢路徑 |
| 12 | MongoDB comparison | `notes/12_mongodb_document_database_comparison.md` | 寫出 relational vs document 比較報告 |

## Project Sequence

1. `projects/01_beginner_sql_analytics/`
2. `projects/02_schema_design/`
3. `projects/03_query_optimization_explain/`
4. `projects/04_duckdb_parquet_analytics/`
5. `projects/05_postgres_indexing/`
6. `projects/06_trino_hive_conceptual_lab/`
7. `projects/07_mongodb_comparison_lab/`

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python scripts/generate_sample_data.py --rows 1000
python scripts/convert_csv_to_parquet.py
docker compose up -d postgres mongodb
```

可先用 DuckDB 完成本機練習，再啟動 PostgreSQL 或 MongoDB。Trino/Hive 在本 repo 中偏概念與查詢樣板，完整叢集設定請參考官方文件。

## Suggested Learning Path

先讀 `notes/00_how_to_use_this_repo.md`，接著按照 ROADMAP 的週次順序學習。每章都要留下一份 SQL 檔、一段 plan 解讀或一份短報告。學習重點不是背語法，而是能回答：「資料模型是否合理？查詢是否正確？執行計畫是否符合預期？系統限制在哪裡？」

## Copyright and Citation Policy

本 repo 只使用原創說明與 synthetic sample data。請不要複製課程講義、作業題目或書籍內容。引用外部材料時，優先引用官方文件與課程官方網站，並在 `references/source_map.md` 保留來源連結。
