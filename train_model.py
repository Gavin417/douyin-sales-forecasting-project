import pandas as pd
import os
import psycopg2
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

# remove null rows
df = df.dropna()

# features and target
X = df[[
    'daily_revenue',
    'total_orders',
    'month',
    'weekday',
    'is_weekend',
    'lag_1',
    'lag_3',
    'lag_7',
    'lag_14',
    'rolling_mean_7',
    'rolling_mean_14',
    'rolling_std_7'
]]
y = df['daily_quantity']

# split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, shuffle=False
)

# Baseline Model
baseline_pred = X_test["rolling_mean_7"]

baseline_mae = mean_absolute_error(y_test, baseline_pred)
baseline_rmse = mean_squared_error(y_test, baseline_pred) ** 0.5
baseline_mape = (abs((y_test - baseline_pred) / y_test)).mean() * 100

print("Baseline MAE:", baseline_mae)
print("Baseline RMSE:", baseline_rmse)
print("Baseline MAPE:", baseline_mape)

# Linear Regression Model
linear_model = LinearRegression()
linear_model.fit(X_train, y_train)

linear_pred = linear_model.predict(X_test)

linear_mae = mean_absolute_error(y_test, linear_pred)
linear_rmse = mean_squared_error(y_test, linear_pred) ** 0.5
linear_mape = (abs((y_test - linear_pred) / y_test)).mean() * 100

print("Linear Regression MAE:", linear_mae)
print("Linear Regression RMSE:", linear_rmse)
print("Linear Regression MAPE:", linear_mape)

# model
model = XGBRegressor(
    n_estimators=100,
    max_depth=3,
    learning_rate=0.1
)

model.fit(X_train, y_train)

# predict
predictions = model.predict(X_test)

# evaluate
mae = mean_absolute_error(y_test, predictions)
rmse = mean_squared_error(y_test, predictions) ** 0.5

mape = (abs((y_test - predictions) / y_test)).mean() * 100

print("RMSE:", rmse)
print("MAPE:", mape)
print("MAE:", mae)
print("Predictions:", predictions[:10])

prediction_results = pd.DataFrame({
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
    "outputs/predictions/december_2025_predictions.csv",
    index=False
)

print("\nSaved prediction results to outputs/predictions/december_2025_predictions.csv")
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

last_row = X.iloc[-1:]

future_pred = model.predict(last_row)

print("Next day forecast:", future_pred)

future_predictions = []

last_lag_1 = X.iloc[-1]["lag_1"]
last_lag_7 = X.iloc[-1]["lag_7"]
last_rolling = X.iloc[-1]["rolling_mean_7"]

for i in range(7):

    future_X = pd.DataFrame({
    	"daily_revenue": [X.iloc[-1]["daily_revenue"]],
    	"total_orders": [X.iloc[-1]["total_orders"]],
    	"month": [X.iloc[-1]["month"]],
    	"weekday": [X.iloc[-1]["weekday"]],
    	"is_weekend": [X.iloc[-1]["is_weekend"]],

    	"lag_1": [last_lag_1],
    	"lag_3": [last_lag_1],
    	"lag_7": [last_lag_7],
    	"lag_14": [last_lag_7],

    "rolling_mean_7": [last_rolling],
    "rolling_mean_14": [last_rolling],
    "rolling_std_7": [X.iloc[-1]["rolling_std_7"]]
})
    pred = model.predict(future_X)[0]
    future_predictions.append(pred)

    # 更新下一轮输入（模拟未来滚动）
    last_lag_7 = last_lag_1
    last_lag_1 = pred
    last_rolling = (last_rolling * 6 + pred) / 7

print("Next 7 days forecast:")
for idx, val in enumerate(future_predictions, 1):
    print(f"Day +{idx}: {val:.2f}")
