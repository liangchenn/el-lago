db.orders.aggregate([
  { $match: { order_status: "paid" } },
  {
    $group: {
      _id: "$customer_id",
      order_count: { $sum: 1 },
      revenue: { $sum: "$total_amount" }
    }
  },
  { $sort: { revenue: -1 } },
  { $limit: 20 }
]);

db.orders.aggregate([
  { $unwind: "$items" },
  {
    $group: {
      _id: "$items.category",
      units: { $sum: "$items.quantity" },
      revenue: { $sum: { $multiply: ["$items.quantity", "$items.unit_price"] } }
    }
  },
  { $sort: { revenue: -1 } }
]);
