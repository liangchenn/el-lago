# MongoDB Document Database Comparison

## Learning Objectives

- 理解 document model 與 relational model 的差異。
- 使用 aggregation pipeline 表達分析邏輯。
- 判斷何時適合嵌入文件、何時應保留參照。

## Key Concepts

- document database 常把常一起讀取的資料放在同一份文件。
- denormalization 可以降低 read complexity，但提高更新成本。
- MongoDB aggregation pipeline 是 staged data transformation。

## Practical SQL Examples

```javascript
db.orders.aggregate([
  { $match: { order_status: "paid" } },
  { $group: { _id: "$customer_id", revenue: { $sum: "$total_amount" } } },
  { $sort: { revenue: -1 } }
]);
```

## Mini Lab

把 normalized orders/order_items/products 模型改寫成 MongoDB document 設計，並說明取捨。

## Recommended Source Materials

- MongoDB data modeling: https://www.mongodb.com/docs/manual/data-modeling/
- MongoDB aggregation: https://www.mongodb.com/docs/manual/aggregation/

## Expected Deliverables

- 一份 relational vs document comparison memo。
- 一個 aggregation pipeline。
- 一段說明 embedding 與 referencing 的選擇。

## Common Mistakes

- 把 SQL schema 直接搬到 document database。
- 過度嵌入造成文件過大或更新困難。
- 忽略查詢模式就先決定資料模型。

## Reflection Questions

- 你的資料主要是一起讀，還是分開更新？
- 哪些 consistency rule 在 document model 中比較難維持？
