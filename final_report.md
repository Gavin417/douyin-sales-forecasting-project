# Final Report: Douyin Sales Forecasting & Discount Analysis

## 1. Project Objective

The goal of this project was to build a complete end-to-end machine learning workflow using 2025 Douyin e-commerce sales data.

The main business objective was:

- predict future SKU-level daily sales
- analyze discount effectiveness
- understand product performance trends

The core business question:

> Can we use 2025 Douyin sales data to forecast product sales and understand how discounts affect performance?

---

## 2. Data Overview

The dataset contains order-level sales records including:

- order IDs
- SKU IDs
- product names
- quantity
- product amount
- payable amount
- discount amounts
- service fees
- order completion time

Main prediction target:

```text
daily_quantity
```

The raw table:

```text
douyin_orders_raw
```

The aggregated modeling table:

```text
douyin_daily_sku_sales
```

---

## 3. Data Cleaning Process

Data cleaning included:

- duplicate checks
- missing value checks
- invalid date checks
- abnormal quantity checks
- abnormal amount checks

Cleaning actions:

- renamed Chinese columns into English
- converted datetime fields
- filled missing money values with 0
- removed duplicate rows
- created daily SKU-level aggregation

---

## 4. EDA Findings

Main EDA findings:

### Sales Trend

- clear seasonality exists
- strongest sales months were March, April, and October
- weakest sales months were June and July

### Product Performance

- fish oil and omega-3 products dominated sales
- children’s DHA products performed strongly

### Discount Analysis

- niche products relied heavily on discounts
- high-performing products often had low discount dependency

---

## 5. Feature Engineering

Created features included:

### Date Features

- day_of_week
- month
- week_of_year
- is_weekend

### Sales History Features

- sales_last_1_day
- sales_last_3_days
- sales_last_7_days
- rolling_7_day_avg_sales

### Pricing Features

- avg_paid_price
- discount_rate
- service_fee_rate

These features were designed to capture:

- seasonality
- short-term momentum
- pricing behavior

---

## 6. Model Comparison

Three models were trained:

### Baseline Model

Results:

- MAE: 94.76
- RMSE: 149.65
- MAPE: 72.94%

---

### Linear Regression

Results:

- MAE: 31.59
- RMSE: 42.83
- MAPE: 20.26%

Best-performing model.

---

### XGBoost

Results:

- MAE: 34.87
- RMSE: 49.20
- MAPE: 47.05%

Strong model but less stable than Linear Regression.

---

## 7. Business Insights

Main business insights:

- fish oil products are the company’s strongest product category
- children’s nutrition products show stable demand
- premium products perform well with low discounts
- niche products depend heavily on promotions
- sales have clear seasonal peaks

---

## 8. Model Limitations

Current limitations:

- no product cost data
- no holiday/event features
- missing sales dates in source data
- no inventory stockout information
- limited external market features

These factors may affect prediction accuracy.

---

## 9. Next Steps

Possible future improvements:

- add holiday features
- add marketing event features
- build inventory planning model
- build product ranking model
- build Streamlit dashboard
- improve XGBoost with hyperparameter tuning

---

## Conclusion

This project successfully built a full machine learning pipeline from raw business data to predictive modeling and business analysis.

The final output provides both forecasting ability and business decision support, helping the company better understand product performance, discount strategy, and future demand planning.
