db.orders.insertOne({
  order_id: 1,
  customer_id: 10,
  order_status: "paid",
  ordered_at: ISODate("2026-01-01T10:00:00Z"),
  total_amount: 49.50,
  items: [
    {
      product_id: 3,
      sku: "SKU-0003",
      category: "books",
      quantity: 2,
      unit_price: 24.75
    }
  ]
});

db.orders.aggregate([
  { $match: { order_status: "paid" } },
  { $group: { _id: "$customer_id", revenue: { $sum: "$total_amount" } } },
  { $sort: { revenue: -1 } }
]);
