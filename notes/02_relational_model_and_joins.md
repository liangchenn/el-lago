# Relational Model and Joins

## Learning Objectives

- 理解 table、row、attribute、key、relationship。
- 正確使用 inner、left、semi、anti join。
- 判斷 join 是否改變資料粒度。

## Key Concepts

- primary key 保證 row identity。
- foreign key 表示參照關係，但不等於一定要 join。
- many-to-many 通常需要 bridge table。

## Practical SQL Examples

```sql
SELECT c.customer_id, c.email, COUNT(o.order_id) AS order_count
FROM customers AS c
LEFT JOIN orders AS o
  ON c.customer_id = o.customer_id
GROUP BY c.customer_id, c.email;
```

## Mini Lab

找出「有註冊但從未下單」的 customers，並解釋為什麼用 `LEFT JOIN ... IS NULL`。

## Recommended Source Materials

- CS50 SQL relations: https://cs50.harvard.edu/sql/
- PostgreSQL joins tutorial: https://www.postgresql.org/docs/current/tutorial-join.html

## Expected Deliverables

- 一份 join checklist。
- 三個查詢：inner join、left join、anti join。

## Common Mistakes

- join key 不完整造成 row multiplication。
- 在 left join 後的 `WHERE` 條件意外變成 inner join。
- 混淆 entity grain 與 event grain。

## Reflection Questions

- 目前查詢的 base table 是哪個 entity？
- join 後 row count 是否符合預期？
