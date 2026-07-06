# Final Project Report

# Douyin Daily SKU Demand Forecasting

Author: Gavin Zhang

University of Toronto

---

# Executive Summary

This project develops an end-to-end machine learning forecasting pipeline to predict daily SKU-level sales for a Douyin e-commerce business. The objective is to improve demand forecasting accuracy by incorporating historical sales information, promotional campaigns, holiday effects, and rolling statistical features into machine learning models.

Three forecasting models were implemented and compared:

- Baseline Forecast
- Linear Regression
- XGBoost Regressor

In addition to model development, the project includes data preprocessing, feature engineering, prediction visualization, and business-oriented error analysis.

---

# Business Problem

Demand forecasting plays an important role in inventory management, procurement planning, and promotional decision making.

Daily product demand on Douyin is highly volatile because of:

- Large promotional campaigns (618, Double 11, Double 12)
- Public holidays
- Seasonal shopping behavior
- Weekend purchasing patterns
- Product-specific demand differences

Traditional forecasting methods often underestimate sudden sales spikes during promotional events. Therefore, a forecasting model that incorporates business-specific features is required.

---

# Dataset Description

The dataset consists of daily SKU-level transaction records stored in PostgreSQL.

Each observation represents one SKU on one day.

Main variables include:

- Sales Date
- SKU ID
- Product ID
- Daily Sales Quantity
- Discount Rate
- Average Paid Price

Target Variable:

**Daily Sales Quantity**

---

# Data Preprocessing

The preprocessing pipeline includes:

- Missing value inspection
- Duplicate record validation
- Date formatting
- SKU-level aggregation
- Feature table generation using PostgreSQL
- Time-series ordering

Instead of randomly splitting observations, the dataset is divided chronologically into:

- Training Set
- Validation Set
- Test Set

This better reflects real-world forecasting scenarios.

---

# Feature Engineering

Feature engineering is the most important component of this project.

## Calendar Features

- Month
- Weekday
- Weekend indicator

## Holiday Features

- Public Holiday
- Spring Festival
- National Day

## Promotion Features

- 618
- Double 11
- Double 12
- Promotion windows

## Campaign Timing Features

Instead of simply indicating whether a campaign occurs, additional timing features were introduced:

- Days to nearest campaign
- Days from 618
- Days from Double 11
- Days from Double 12

These features allow the model to learn demand growth before campaigns and demand decay after campaigns.

## Lag Features

Historical sales information was incorporated using:

- Lag 1
- Lag 3
- Lag 7
- Lag 14

## Rolling Statistics

Multiple rolling statistics were constructed:

- Rolling Mean (3-day)
- Rolling Mean (7-day)
- Rolling Mean (14-day)
- Rolling Standard Deviation (3-day)
- Rolling Standard Deviation (7-day)
- Rolling Maximum (7-day)
- Rolling Minimum (7-day)

These features capture both short-term demand fluctuations and long-term sales trends.

## Price Features

Additional business-related variables include:

- Previous Discount Rate
- Previous Average Paid Price

---

# Machine Learning Models

Three forecasting approaches were evaluated.

## Baseline Model

Uses the previous 7-day rolling average as the prediction.

This provides a simple benchmark.

## Linear Regression

A statistical model used as a baseline machine learning algorithm.

Advantages:

- Easy to interpret
- Fast to train
- Good baseline performance

## XGBoost

Gradient Boosting Decision Trees were used to capture nonlinear relationships between:

- Historical demand
- Promotional campaigns
- Holiday effects
- Pricing information
- Rolling statistics

---

# Model Evaluation

Models were evaluated using multiple forecasting metrics.

Evaluation Metrics:

- Mean Absolute Error (MAE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Percentage Error (MAPE)
- Weighted Absolute Percentage Error (WAPE)

Using multiple metrics provides a more comprehensive evaluation of forecasting performance.

---

# Prediction Visualization

Several visualization tools were developed to assess forecasting quality.

Generated charts include:

- Actual vs Predicted Time Series
- Actual vs Predicted Scatter Plot
- Single SKU Forecast
- Top Prediction Errors

These visualizations help identify systematic forecasting errors.

---

# Error Analysis

Prediction errors were analyzed to identify model weaknesses.

Main observations include:

- Promotional spikes remain difficult to predict.
- Extremely low-volume SKUs inflate MAPE.
- Short-term rolling statistics improve local demand estimation.
- Campaign timing features improve promotional trend learning.

Worst-performing SKUs were automatically identified for further business investigation.

---

# Business Insights

Several business insights were obtained.

### Promotion Effects

Sales increase significantly during major campaigns such as 618 and Double 11.

### Holiday Demand

Holiday periods introduce additional volatility that cannot be captured by historical averages alone.

### Short-Term Momentum

Recent sales behavior provides stronger predictive power than long historical averages.

### Inventory Planning

Improved forecasting accuracy can reduce stock shortages during promotional periods while avoiding unnecessary inventory accumulation.

---

# Limitations

Current limitations include:

- Only one year of historical data
- Limited promotional events available for learning
- Limited SKU attributes
- Extreme demand spikes remain challenging

These limitations restrict the ability of the model to fully learn long-term promotional patterns.

---

# Future Improvements

Potential improvements include:

- Multiple years of historical sales data
- Hyperparameter optimization
- Time-series cross validation
- SKU-level statistical profiling
- Advanced forecasting models (LightGBM, CatBoost, TFT)
- Sample weighting for promotional periods

---

# Conclusion

This project successfully develops an end-to-end demand forecasting pipeline for Douyin daily SKU sales.

Compared with a simple baseline forecasting approach, the project incorporates extensive feature engineering, business-specific promotional knowledge, rolling statistical features, and machine learning models to improve forecasting performance.

Beyond predictive accuracy, the project demonstrates a complete industrial forecasting workflow including data preprocessing, feature engineering, model evaluation, visualization, and business interpretation.

The project serves as a practical example of applying machine learning techniques to real-world e-commerce demand forecasting.
