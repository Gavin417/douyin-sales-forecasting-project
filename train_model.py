import pandas as pd
import os
import psycopg2
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from xgboost import XGBRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error

# connect PostgreSQL
conn = psycopg2.connect(
    dbname="douyin_ml",
    user="postgres",
    password="123456",
    host="localhost",
    port="5432"
)

# load feature table
query = "SELECT * FROM forecast_features_v2;"
df = pd.read_sql(query, conn)

df['sales_date'] = pd.to_datetime(df['sales_date'])

# remove null rows
df = df.dropna()

df['sku_id'] = df['sku_id'].astype('category').cat.codes

# features and target
X = df[[
    'sku_id',
    'month',
    'weekday',
    'is_weekend',
    'is_618',
    'is_618_peak',
    'is_double11',
    'is_double11_peak',
    'is_double12',
    'is_double12_peak',
    'is_public_holiday',
    'is_spring_festival_window',
    'is_national_day_window',
    'days_to_nearest_campaign',
    'days_from_618',
    'days_from_double11',
    'days_from_double12',
    'lag_1',
    'lag_3',
    'lag_7',
    'lag_14',
    'rolling_mean_7',
    'rolling_mean_14',
    'rolling_std_7',
    'rolling_mean_3',
    'rolling_std_3',
    'rolling_max_7',
    'rolling_min_7',
    'discount_rate_lag_1',
    'avg_paid_price_lag_1'
]]
y = df['daily_quantity']

# time-based split
train_df = df[df['sales_date'] < '2025-11-01']
val_df = df[(df['sales_date'] >= '2025-11-01') & (df['sales_date'] < '2025-12-01')]
test_df = df[df['sales_date'] >= '2025-12-01']

X_train = train_df[X.columns]
y_train = train_df['daily_quantity']

X_val = val_df[X.columns]
y_val = val_df['daily_quantity']

X_test = test_df[X.columns]
y_test = test_df['daily_quantity']

# Baseline Model
baseline_pred = X_test["rolling_mean_7"]

baseline_mae = mean_absolute_error(y_test, baseline_pred)
baseline_rmse = mean_squared_error(y_test, baseline_pred) ** 0.5
baseline_mape = (abs((y_test - baseline_pred) / y_test)).mean() * 100
baseline_wape = (
    abs(y_test - baseline_pred).sum() / y_test.sum()
) * 100

print("Baseline MAE:", baseline_mae)
print("Baseline RMSE:", baseline_rmse)
print("Baseline MAPE:", baseline_mape)
print("Baseline WAPE:", baseline_wape)

# Linear Regression Model
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

linear_pred = linear_model.predict(X_test)

linear_mae = mean_absolute_error(y_test, linear_pred)
linear_rmse = mean_squared_error(y_test, linear_pred) ** 0.5
linear_mape = (abs((y_test - linear_pred) / y_test)).mean() * 100
linear_wape = (
    abs(y_test - linear_pred).sum() / y_test.sum()
) * 100

print("Linear Regression MAE:", linear_mae)
print("Linear Regression RMSE:", linear_rmse)
print("Linear Regression MAPE:", linear_mape)

# model
xgb_model = XGBRegressor(
    n_estimators=500,
    max_depth=4,
    learning_rate=0.03,
    subsample=0.8,
    colsample_bytree=0.8,
    reg_alpha=1,
    reg_lambda=1,
    objective='reg:squarederror',
    random_state=42
)


xgb_model.fit(
    X_train,
    y_train,
    eval_set=[(X_val, y_val)],
    verbose=False
)

# predict
predictions = xgb_model.predict(X_test)

# evaluate
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5

mape = (abs((y_test - predictions) / y_test)).mean() * 100

wape = (
    abs(y_test - predictions).sum() / y_test.sum()
) * 100

print("RMSE:", rmse)
print("MAPE:", mape)
print("MAE:", mae)
print("WAPE:", wape)
print("Predictions:", predictions[:10])

prediction_results = pd.DataFrame({
    "sales_date": df.loc[y_test.index, "sales_date"].values,
    "sku_id": df.loc[y_test.index, "sku_id"].values,
    "actual_daily_quantity": y_test.values,
    "predicted_daily_quantity": predictions
})

prediction_results["prediction_error"] = (
    prediction_results["predicted_daily_quantity"]
    - prediction_results["actual_daily_quantity"]
)

prediction_results["absolute_error"] = (
    prediction_results["prediction_error"].abs()
)

prediction_results["percentage_error"] = (
    prediction_results["absolute_error"]
    / prediction_results["actual_daily_quantity"]
) * 100

os.makedirs("outputs/predictions", exist_ok=True)

prediction_results.to_csv(
    "outputs/predictions/full_year_2025_predictions.csv",
    index=False
)

os.makedirs("outputs/charts", exist_ok=True)

# 1. Scatter plot: actual vs predicted
plt.figure(figsize=(7, 7))
plt.scatter(
    prediction_results["actual_daily_quantity"],
    prediction_results["predicted_daily_quantity"],
    alpha=0.5
)

max_value = max(
    prediction_results["actual_daily_quantity"].max(),
    prediction_results["predicted_daily_quantity"].max()
)

plt.plot([0, max_value], [0, max_value], linestyle="--", color="red")
plt.title("Actual vs Predicted Daily SKU Sales")
plt.xlabel("Actual Daily Quantity")






plt.ylabel("Predicted Daily Quantity")
plt.tight_layout()
plt.savefig("outputs/charts/actual_vs_predicted_scatter.png", dpi=300)
plt.close()

# 2. Top 10 largest prediction errors
top_errors = prediction_results.sort_values(
    by="absolute_error",
    ascending=False
).head(10)

plt.figure(figsize=(10, 6))
plt.bar(
    range(len(top_errors)),
    top_errors["absolute_error"]
)
plt.xticks(
    range(len(top_errors)),
    top_errors["sku_id"].astype(str),
    rotation=45,
    ha="right"
)
plt.title("Top 10 SKU Prediction Errors")
plt.xlabel("SKU ID")
plt.ylabel("Absolute Error")
plt.tight_layout()
plt.savefig("outputs/charts/top_10_prediction_errors.png", dpi=300)
plt.close()

# 3. Time series for the SKU with the most December records
top_sku = (
    prediction_results["sku_id"]
    .value_counts()
    .idxmax()
)

sku_plot_df = prediction_results[
    prediction_results["sku_id"] == top_sku
].sort_values("sales_date")

plt.figure(figsize=(12, 6))
plt.plot(
    sku_plot_df["sales_date"],
    sku_plot_df["actual_daily_quantity"],
    marker="o",
    label="Actual"
)
plt.plot(
    sku_plot_df["sales_date"],
    sku_plot_df["predicted_daily_quantity"],
    marker="o",
    label="Predicted"
)
plt.title(f"Actual vs Predicted Daily Sales for SKU {top_sku}")
plt.xlabel("Sales Date")
plt.ylabel("Daily Quantity")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("outputs/charts/actual_vs_predicted_single_sku.png", dpi=300)
plt.close()

print("Saved updated charts to outputs/charts/")

print("\nSaved prediction results to outputs/predictions/full_year_2025_predictions.csv")
worst_predictions = prediction_results.sort_values(
    by="absolute_error",
    ascending=False
).head(5)

print("\nWorst-performing SKUs (Top 5 largest errors):")
print(worst_predictions)
model_comparison = pd.DataFrame({
    "Model": [
        "7-day average baseline",
        "Linear Regression",
        "XGBoost"
    ],
    "MAE": [
        baseline_mae,
        linear_mae,
        mae
    ],
    "RMSE": [
        baseline_rmse,
        linear_rmse,
        rmse
    ],
    "MAPE": [
        baseline_mape,
        linear_mape,
        mape
    ]
})

os.makedirs("outputs/model_metrics", exist_ok=True)

model_comparison.to_csv(
    "outputs/model_metrics/model_comparison.csv",
    index=False
)

print("\nModel Comparison:")
print(model_comparison)
print("\nSaved model comparison to outputs/model_metrics/model_comparison.csv")

