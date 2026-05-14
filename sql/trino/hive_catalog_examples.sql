SHOW CATALOGS;
SHOW SCHEMAS FROM hive;
SHOW TABLES FROM hive.analytics;

SELECT *
FROM hive.analytics.orders
LIMIT 10;

SELECT order_status, COUNT(*) AS order_count
FROM hive.analytics.orders
GROUP BY order_status;
