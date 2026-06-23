-- Top-selling SKUs
SELECT sku_id, product_name, SUM(daily_quantity) AS total_sales
FROM douyin_daily_sku_sales
GROUP BY sku_id, product_name
ORDER BY total_sales DESC
LIMIT 10;

-- Highest payable amount
SELECT sku_id, product_name, SUM(daily_payable_amount) AS total_payable
FROM douyin_daily_sku_sales
GROUP BY sku_id, product_name
ORDER BY total_payable DESC
LIMIT 10;

-- Highest net revenue
SELECT sku_id, product_name, SUM(daily_estimated_net_revenue) AS total_net_revenue
FROM douyin_daily_sku_sales
GROUP BY sku_id, product_name
ORDER BY total_net_revenue DESC
LIMIT 10;

-- High-discount products
SELECT sku_id, product_name, AVG(discount_rate) AS avg_discount_rate
FROM douyin_daily_sku_sales
GROUP BY sku_id, product_name
ORDER BY avg_discount_rate DESC
LIMIT 10;

-- Strong low-discount products
SELECT sku_id, product_name,
       SUM(daily_quantity) AS total_sales,
       AVG(discount_rate) AS avg_discount_rate
FROM douyin_daily_sku_sales
GROUP BY sku_id, product_name
HAVING AVG(discount_rate) < 0.10
ORDER BY total_sales DESC
LIMIT 10;

-- Monthly sales trend
SELECT EXTRACT(MONTH FROM sales_date) AS month,
       SUM(daily_quantity) AS total_sales
FROM douyin_daily_sku_sales
GROUP BY month
ORDER BY total_sales DESC;

