# Schema Design and Normalization

## Learning Objectives

- 設計 customers、orders、order_items、products schema。
- 理解 1NF、2NF、3NF 的實務意義。
- 分辨 normalization 與 denormalization 的 trade-off。

## Key Concepts

- normalization 主要降低更新異常與重複資料。
- analytics model 常會為查詢便利做適度 denormalization。
- constraints 是 schema design 的一部分，不是事後補充。

## Practical SQL Examples

```sql
CREATE TABLE products (
  product_id INTEGER PRIMARY KEY,
  sku TEXT NOT NULL UNIQUE,
  product_name TEXT NOT NULL,
  category TEXT NOT NULL,
  unit_price NUMERIC(10, 2) NOT NULL CHECK (unit_price >= 0)
);
```

## Mini Lab

把一張包含 customer、order、product 欄位的寬表拆成 normalized tables。

## Recommended Source Materials

- PostgreSQL DDL docs: https://www.postgresql.org/docs/current/ddl.html
- CMU 15-445/645: https://15445.courses.cs.cmu.edu/

## Expected Deliverables

- ERD 或文字版 table relationship。
- DDL 檔與設計理由。

## Common Mistakes

- 沒有定義 natural key 與 surrogate key 的界線。
- 把可重複的 item list 塞進單一欄位。
- 為了查詢方便而提前犧牲一致性。

## Reflection Questions

- 哪些資料更新時最容易造成 anomaly？
- 哪些欄位應該由資料庫約束？
