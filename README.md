# Douyin Sales Forecasting Project

## Project Overview

This project builds a complete end-to-end machine learning workflow using real 2025 Douyin e-commerce sales data.

The goal is to forecast future SKU-level daily sales and analyze how discounts affect product performance.

This project covers:

- Data cleaning
- SQL database design
- Exploratory data analysis (EDA)
- Feature engineering
- Machine learning model training
- Model evaluation
- Business insights generation

The final business question:

> Can we use 2025 Douyin sales data to predict future product-level sales and understand how discounts affect product performance?

---

## Project Structure

```text
douyin-ml-project/
│
├── data/
│   ├── raw/
│   ├── processed/
│
├── sql/
│   ├── create_tables.sql
│   ├── daily_sku_sales.sql
│   ├── business_queries.sql
│
├── scripts/
│
├── notebooks/
│
├── outputs/
│   ├── charts/
│   ├── predictions/
│   ├── model_metrics/
│
├── business_insights.md
├── data_quality_report.md
├── final_report.md
├── requirements.txt
├── train_model.py
├── README.md
└── .gitignore
```

---

## Tech Stack

### Programming

- Python
- SQL
- Bash

### Libraries

- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Psycopg2

### Tools

- PostgreSQL
- Git
- GitHub
- WSL / Ubuntu

---

## Database Design

### Raw Table

```sql
douyin_orders_raw
```

Stores cleaned order-level sales data.

### Aggregated Daily SKU Table

```sql
douyin_daily_sku_sales
```

Main table used for analysis and machine learning.

Main columns:

- sales_date
- sku_id
- product_id
- product_name
- daily_quantity
- daily_payable_amount
- daily_estimated_net_revenue
- discount_rate
- avg_paid_price

---

## Machine Learning Workflow

### 1. Data Cleaning

Performed:

- duplicate checks
- missing value checks
- invalid date checks
- abnormal quantity checks
- abnormal amount checks

---

### 2. Feature Engineering

Created:

#### Date Features

- day_of_week
- month
- week_of_year
- is_weekend

#### Historical Sales Features

- sales_last_1_day
- sales_last_3_days
- sales_last_7_days
- rolling_7_day_avg_sales

#### Discount Features

- discount_rate
- avg_paid_price

---

### 3. Train / Validation / Test Split

Time-based split:

- Training: January – October 2025
- Validation: November 2025
- Test: December 2025

Random split was avoided to prevent data leakage.

---

## Models

### Baseline Model

7-day average baseline.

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

Performed well but less stable than Linear Regression.

---

## Prediction Results

Saved under:

```text
outputs/predictions/december_2025_predictions.csv
```

Includes:

- actual_daily_quantity
- predicted_daily_quantity
- prediction_error
- absolute_error
- percentage_error

## Reports

Project documentation:

- `data_quality_report.md`
- `business_insights.md`
- `final_report.md`

---

## Business Insights

Main findings:

### Strongest-selling products

- Fish oil products
- Omega-3 products
- Children's DHA products

---

### Highest revenue products

Premium fish oil products generated the highest payable revenue and net revenue.

---

### Discount Strategy

Some niche products relied heavily on discounts but still showed weak sales.

High-performing products often maintained strong sales with low discount rates.

---

### Seasonality

Peak sales months:

- March
- April
- October

Weakest sales months:

- June
- July

---

## Model Limitations

- No product cost data, so net revenue is only estimated.
- Limited external features (holiday, campaign events).
- Some missing dates in source data.
- Seasonal patterns may affect long-term forecasting accuracy.

---

## Future Improvements

- Add holiday features
- Add marketing campaign features
- Build inventory demand planning
- Build product ranking model
- Build Streamlit dashboard

---

## How to Run

Install dependencies:

```bash
pip install -r requirements.txt
```

Activate environment:

```bash
source venv/bin/activate
```

Run training:

```bash
python train_model.py
```

Outputs will be saved under:

```text
outputs/
```

---

## Project Deliverables

This project includes:

- README.md
- requirements.txt
- SQL scripts
- Data quality report
- Final report
- Business insights report
- Model outputs
- Prediction CSV
- Forecasting scripts

---

## Author

Gavin Zhang
