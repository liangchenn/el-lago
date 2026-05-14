# Writing Data Constraints and Transactions

## Learning Objectives

- 使用 primary key、foreign key、unique、check、not null。
- 理解 transaction、commit、rollback。
- 看懂 isolation level 的基本問題。

## Key Concepts

- constraints 把資料品質規則放進資料庫。
- transaction 讓多個寫入步驟成為一個一致性單位。
- isolation level 是正確性與 concurrency 的折衷。

## Practical SQL Examples

```sql
BEGIN;

INSERT INTO orders (order_id, customer_id, order_status, ordered_at, total_amount)
VALUES (10001, 1, 'paid', CURRENT_TIMESTAMP, 42.50);

INSERT INTO order_items (order_item_id, order_id, product_id, quantity, unit_price)
VALUES (20001, 10001, 3, 2, 21.25);

COMMIT;
```

## Mini Lab

嘗試插入不存在 customer 的 order，觀察 foreign key error，並記錄錯誤訊息。

## Recommended Source Materials

- PostgreSQL constraints: https://www.postgresql.org/docs/current/ddl-constraints.html
- PostgreSQL transactions: https://www.postgresql.org/docs/current/tutorial-transactions.html

## Expected Deliverables

- 一個成功 transaction 範例。
- 一個 rollback 範例。
- 一個 constraint violation 記錄。

## Common Mistakes

- 在應用層檢查所有規則，資料庫沒有防線。
- 忘記 rollback 測試資料。
- 把 transaction 開太久造成 lock contention。

## Reflection Questions

- 哪些規則必須由資料庫保證？
- 哪些寫入步驟應該放在同一個 transaction？
