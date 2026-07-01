DROP VIEW IF EXISTS forecast_features_v2;

CREATE VIEW forecast_features_v2 AS
WITH base AS (
    SELECT
        sales_date::date AS sales_date,
        sku_id,
        product_id,
        merchant_sku_code,
        product_name,
        daily_quantity,
        daily_payable_amount,
        discount_rate,
        avg_paid_price,
        EXTRACT(MONTH FROM sales_date)::int AS month,
        EXTRACT(WEEK FROM sales_date)::int AS week_of_year,
        EXTRACT(DOY FROM sales_date)::int AS day_of_year,
        EXTRACT(ISODOW FROM sales_date)::int AS weekday,
        CASE WHEN EXTRACT(ISODOW FROM sales_date) IN (6, 7) THEN 1 ELSE 0 END AS is_weekend
    FROM douyin_daily_sku_sales
    WHERE sales_date IS NOT NULL
),
calendar_features AS (
    SELECT
        *,
        CASE WHEN sales_date BETWEEN DATE '2025-06-01' AND DATE '2025-06-20' THEN 1 ELSE 0 END AS is_618,
        CASE WHEN sales_date = DATE '2025-06-18' THEN 1 ELSE 0 END AS is_618_peak,
        CASE WHEN sales_date BETWEEN DATE '2025-10-24' AND DATE '2025-11-15' THEN 1 ELSE 0 END AS is_double11,
        CASE WHEN sales_date = DATE '2025-11-11' THEN 1 ELSE 0 END AS is_double11_peak,
        CASE WHEN sales_date BETWEEN DATE '2025-12-01' AND DATE '2025-12-15' THEN 1 ELSE 0 END AS is_double12,
        CASE WHEN sales_date = DATE '2025-12-12' THEN 1 ELSE 0 END AS is_double12_peak,
        CASE
            WHEN sales_date IN (
                DATE '2025-01-01',
                DATE '2025-01-28', DATE '2025-01-29', DATE '2025-01-30', DATE '2025-01-31',
                DATE '2025-04-04',
                DATE '2025-05-01', DATE '2025-05-02',
                DATE '2025-05-31',
                DATE '2025-10-01', DATE '2025-10-02', DATE '2025-10-03',
                DATE '2025-10-06'
            ) THEN 1
            ELSE 0
        END AS is_public_holiday,
        CASE WHEN sales_date BETWEEN DATE '2025-01-20' AND DATE '2025-02-05' THEN 1 ELSE 0 END AS is_spring_festival_window,
        CASE WHEN sales_date BETWEEN DATE '2025-10-01' AND DATE '2025-10-08' THEN 1 ELSE 0 END AS is_national_day_window,
        LEAST(
            ABS(sales_date - DATE '2025-06-18'),
            ABS(sales_date - DATE '2025-11-11'),
            ABS(sales_date - DATE '2025-12-12')
        ) AS days_to_nearest_campaign,

       (sales_date - DATE '2025-06-18') AS days_from_618,
       (sales_date - DATE '2025-11-11') AS days_from_double11,
       (sales_date - DATE '2025-12-12') AS days_from_double12

       FROM base

       ),
    lag_features AS (
    SELECT
        *,
        LAG(daily_quantity, 1) OVER sku_window AS lag_1,
        LAG(daily_quantity, 3) OVER sku_window AS lag_3,
        LAG(daily_quantity, 7) OVER sku_window AS lag_7,
        LAG(daily_quantity, 14) OVER sku_window AS lag_14,
        AVG(daily_quantity) OVER (
            PARTITION BY sku_id
            ORDER BY sales_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS rolling_mean_7,
       AVG(daily_quantity) OVER (
            PARTITION BY sku_id
            ORDER BY sales_date
            ROWS BETWEEN 14 PRECEDING AND 1 PRECEDING
        ) AS rolling_mean_14,
        STDDEV_SAMP(daily_quantity) OVER (
            PARTITION BY sku_id
            ORDER BY sales_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS rolling_std_7,
        AVG(daily_quantity) OVER (
            PARTITION BY sku_id
    	    ORDER BY sales_date
            ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
        ) AS rolling_mean_3,

        STDDEV_SAMP(daily_quantity) OVER (
            PARTITION BY sku_id
            ORDER BY sales_date
            ROWS BETWEEN 3 PRECEDING AND 1 PRECEDING
        ) AS rolling_std_3,

        MAX(daily_quantity) OVER (
            PARTITION BY sku_id
            ORDER BY sales_date
            ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
        ) AS rolling_max_7,

MIN(daily_quantity) OVER (
    PARTITION BY sku_id
    ORDER BY sales_date
    ROWS BETWEEN 7 PRECEDING AND 1 PRECEDING
         ) AS rolling_min_7,
        LAG(discount_rate, 1) OVER sku_window AS discount_rate_lag_1,
        LAG(avg_paid_price, 1) OVER sku_window AS avg_paid_price_lag_1
    FROM calendar_features
    WINDOW sku_window AS (PARTITION BY sku_id ORDER BY sales_date)
)
SELECT
    sales_date,
    sku_id,
    product_id,
    merchant_sku_code,
    product_name,
    daily_quantity,
    month,
    week_of_year,
    day_of_year,
    weekday,
    is_weekend,
    is_618,
    is_618_peak,
    is_double11,
    is_double11_peak,
    is_double12,
    is_double12_peak,
    is_public_holiday,
    is_spring_festival_window,
    is_national_day_window,
    days_to_nearest_campaign,
    days_from_618,
    days_from_double11,
    days_from_double12,
    lag_1,
    lag_3,
    lag_7,
    lag_14,
    rolling_mean_7,
    rolling_mean_14,
    rolling_std_7,
    rolling_mean_3,
    rolling_std_3,
    rolling_max_7,
    rolling_min_7,
    discount_rate_lag_1,
    avg_paid_price_lag_1
FROM lag_features;
