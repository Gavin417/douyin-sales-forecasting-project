CREATE TABLE douyin_daily_sku_sales AS
SELECT
    DATE(completed_at) AS sales_date,
    sku_id,
    product_id,
    merchant_sku_code,
    product_name,
    SUM(quantity) AS daily_quantity,
    COUNT(DISTINCT main_order_id) AS order_count,
    COUNT(DISTINCT sub_order_id) AS sub_order_count,
    SUM(product_amount) AS daily_product_amount,
    SUM(payable_amount) AS daily_payable_amount,
    SUM(total_discount) AS daily_total_discount,
    SUM(platform_discount) AS daily_platform_discount,
    SUM(merchant_discount) AS daily_merchant_discount,
    SUM(creator_discount) AS daily_creator_discount,
    SUM(payment_discount) AS daily_payment_discount,
    SUM(service_fee) AS daily_service_fee,
    SUM(red_packet_deduction) AS daily_red_packet_deduction,
    SUM(payable_amount - service_fee) AS daily_estimated_net_revenue,
    SUM(total_discount) / NULLIF(SUM(product_amount), 0) AS discount_rate,
    SUM(payable_amount) / NULLIF(SUM(quantity), 0) AS avg_paid_price
FROM douyin_orders_raw
GROUP BY
    DATE(completed_at),
    sku_id,
    product_id,
    merchant_sku_code,
    product_name;

