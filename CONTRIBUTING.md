# CONTRIBUTING

歡迎補充練習、修正錯字、改善 SQL 範例與新增小型 synthetic dataset。請遵守下列原則：

- 使用原創解釋，不複製課程講義、作業或書籍內容。
- 引用來源時優先使用官方文件，並更新 `references/source_map.md`。
- 不提交大型資料檔；需要資料時使用 `scripts/generate_sample_data.py` 產生。
- SQL identifier、檔名與程式碼註解保持英文，說明文字以繁體中文為主。
- 新增 project 時要包含 `README.md`、starter file 與 `expected_deliverables.md`。

## Review Checklist

- 查詢可以在對應資料庫執行。
- 範例資料不含真實個資。
- Markdown 標題清楚，表格可讀。
- 新增依賴已同步更新 `requirements.txt` 或 `pyproject.toml`。
