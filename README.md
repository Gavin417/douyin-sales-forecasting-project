# Douyin Daily SKU Demand Forecasting

## Project Overview

This project develops a machine learning pipeline to forecast daily SKU-level sales for a Douyin e-commerce business. Accurate demand forecasting helps merchants optimize inventory allocation, improve promotion planning, and reduce stock shortages during major marketing campaigns.

The project covers the complete forecasting workflow, including data cleaning, feature engineering, model training, evaluation, visualization, and business analysis.

---

## Business Problem

Daily product demand on Douyin is highly volatile due to:

- Promotional campaigns (618, Double 11, Double 12)
- Public holidays
- Seasonal effects
- Weekend shopping behavior
- Product-specific demand patterns

Traditional forecasting methods often underestimate sudden sales spikes during promotional periods. This project aims to improve forecasting performance by incorporating campaign-aware features into the machine learning model.

---

## Dataset

The dataset consists of daily SKU-level sales records stored in PostgreSQL.

Main information includes:

- Sales date
- SKU ID
- Product ID
- Daily sales quantity
- Discount rate
- Average paid price

The forecasting target is:

**Daily Sales Quantity**

---

## Feature Engineering

The project includes extensive feature engineering.

### Calendar Features

- Month
- Weekday
- Weekend indicator

### Promotion Features

- 618 Campaign
- Double 11
- Double 12
- Public Holiday Indicator
- Spring Festival Window
- National Day Window

### Campaign Timing Features

- Days to Nearest Campaign
- Days from 618
- Days from Double 11
- Days from Double 12

### Time Series Features

Lag Features

- Lag 1
- Lag 3
- Lag 7
- Lag 14

Rolling Statistics

- Rolling Mean (3-day)
- Rolling Mean (7-day)
- Rolling Mean (14-day)
- Rolling Standard Deviation (3-day)
- Rolling Standard Deviation (7-day)
- Rolling Maximum (7-day)
- Rolling Minimum (7-day)

Price Features

- Previous Discount Rate
- Previous Average Paid Price

---

## Machine Learning Models

Three forecasting models were implemented and compared.

### Baseline Model

Uses the previous 7-day rolling average as the prediction.

### Linear Regression

Serves as a simple statistical benchmark.

### XGBoost Regressor

Gradient Boosting decision tree model designed to capture nonlinear relationships between historical demand, promotional events, and calendar effects.

---

## Model Evaluation

The following metrics are used:

- MAE (Mean Absolute Error)
- RMSE (Root Mean Squared Error)
- MAPE (Mean Absolute Percentage Error)
- WAPE (Weighted Absolute Percentage Error)

Prediction errors are further analyzed using:

- Worst-performing SKUs
- Prediction vs Actual plots
- Scatter plots
- Error ranking

### Model Performance

| Model | MAE | RMSE | MAPE | WAPE |
|------|------:|------:|------:|------:|
| Baseline (7-day Rolling Average) | 2.757 | 4.815 | 143.70% | 79.20% |
| Linear Regression | 2.721 | 4.497 | 144.92% | 78.96% |
| XGBoost | 2.992 | 4.748 | 165.67% | 85.97% |

Although XGBoost did not outperform Linear Regression in overall accuracy, it demonstrates stronger capability for capturing nonlinear demand patterns. The newly introduced promotion timing features and rolling statistical features provide a solid foundation for future improvements once additional historical data becomes available.

---

## Technologies

- Python
- PostgreSQL
- Pandas
- NumPy
- Scikit-learn
- XGBoost
- Matplotlib
- Git
- GitHub

---

## Project Structure

```
douyin-ml-project/
│
├── data/
├── outputs/
│   ├── charts/
│   ├── predictions/
│   └── model_metrics/
├── scripts/
├── sql/
├── train_model.py
├── README.md
├── business_insights.md
├── data_quality_report.md
└── final_report.md
```

---

## Forecast Visualization

### Actual vs Predicted

![Actual vs Predicted](outputs/charts/actual_vs_predicted_new_model.png)

### Prediction Scatter Plot

![Prediction Scatter](outputs/charts/actual_vs_predicted_scatter.png)

### Largest Prediction Errors

![Top Errors](outputs/charts/top_10_prediction_errors.png)

## Future Improvements

---

Potential future improvements include:

- Collect multiple years of historical sales data
- Hyperparameter tuning using Grid Search or Bayesian Optimization
- Time-series cross-validation
- Additional SKU-level statistical features
- More advanced forecasting models such as LightGBM or Temporal Fusion Transformer (TFT)

---

## Author

**Gavin Zhang**

