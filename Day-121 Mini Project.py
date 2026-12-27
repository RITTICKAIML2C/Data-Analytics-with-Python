# Retail Demand Forecasting Report
# Imagine management wants to estimate sales for the next 14 days to help with inventory planning.

# Your task is to produce a forecast report that includes:
# 1. The last 14 days of actual sales.
# 2. The ARIMA forecast for the 14-day test period.
# 3. MAE, RMSE, and MAPE.
# 4. A chart showing actual versus predicted sales.
# 5. A short business recommendation.
# Start by creating a forecast summary:
# forecast_report = results.copy()forecast_report["Absolute_Error"] = (    forecast_report["Actual"] - forecast_report["Forecast"]).abs()forecast_report["Percentage_Error"] = (    forecast_report["Absolute_Error"]    / forecast_report["Actual"].abs()) * 100print(forecast_report.tail(14))



# Then answer these business questions:
# 1. Would you use this model alone to determine inventory levels? Why or why not?
# 2. What could happen if the model consistently underestimates weekend sales?
# 3. How would a stockout affect the usefulness of historical sales data?
# 4. Why should a business compare ARIMA with a simple baseline forecast?
# 5. How could you improve the model to account for weekly seasonality?

# Part 4 — Advanced Challenge 🔥
# Compare ARIMA against a simple seasonal-naive forecast.

# A seasonal-naive model predicts that sales will equal sales from the same weekday one week earlier.

# For the test period:
# seasonal_naive_forecast = train["Sales"].iloc[-7:].tolist()seasonal_naive_forecast = pd.Series(    seasonal_naive_forecast * (len(test) // 7)    + seasonal_naive_forecast[:len(test) % 7],    index=test.index)naive_mae = mean_absolute_error(    test["Sales"],    seasonal_naive_forecast)naive_rmse = np.sqrt(    mean_squared_error(        test["Sales"],        seasonal_naive_forecast    ))print("ARIMA MAE:", round(mae, 2))print("Seasonal-naive MAE:", round(naive_mae, 2))print("ARIMA RMSE:", round(rmse, 2))print("Seasonal-naive RMSE:", round(naive_rmse, 2))



# Interpretation challenge: Which model performs better on the test data, and what does that suggest about your choice of forecasting model?

# Remember that this seasonal-naive implementation repeats the last observed seven-day pattern. It doesn't explicitly model the upward trend, so the comparison is useful but not exhaustive.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error, mean_squared_error

# ==========================================
# 1. Generate & Split Dataset
# ==========================================
np.random.seed(42)
n = 240
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")

trend = np.linspace(1000, 1600, n)
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
weekly_seasonality = weekday_effects[dates.dayofweek]
noise = np.random.normal(0, 50, n)

sales = trend + weekly_seasonality + noise

df = pd.DataFrame({"Date": dates, "Sales": sales})
df = df.set_index("Date")

train = df.iloc[:200]
test = df.iloc[200:]

# ==========================================
# 2. Train ARIMA Model & Forecast
# ==========================================
model = ARIMA(train["Sales"], order=(1, 1, 1))
model_fit = model.fit()

forecast_result = model_fit.get_forecast(steps=len(test))
forecast = forecast_result.predicted_mean
confidence_intervals = forecast_result.conf_int()

forecast.index = test.index
confidence_intervals.index = test.index

results = pd.DataFrame({
    "Actual": test["Sales"],
    "Forecast": forecast
})

# ==========================================
# 3. Retail Demand Forecasting Report Summary
# ==========================================
forecast_report = results.copy()
forecast_report["Absolute_Error"] = (
    forecast_report["Actual"] - forecast_report["Forecast"]
).abs()
forecast_report["Percentage_Error"] = (
    forecast_report["Absolute_Error"] / forecast_report["Actual"].abs()
) * 100

print("--- Last 14 Days Forecast Report ---")
print(forecast_report.tail(14))

# Accuracy metrics for ARIMA
mae = mean_absolute_error(results["Actual"], results["Forecast"])
rmse = np.sqrt(mean_squared_error(results["Actual"], results["Forecast"]))
mape = (np.abs((results["Actual"] - results["Forecast"]) / results["Actual"]).mean()) * 100

# ==========================================
# 4. Advanced Challenge: Seasonal-Naive Forecast
# ==========================================
seasonal_naive_forecast = train["Sales"].iloc[-7:].tolist()
seasonal_naive_forecast = pd.Series(
    seasonal_naive_forecast * (len(test) // 7)
    + seasonal_naive_forecast[:len(test) % 7],
    index=test.index
)

naive_mae = mean_absolute_error(test["Sales"], seasonal_naive_forecast)
naive_rmse = np.sqrt(mean_squared_error(test["Sales"], seasonal_naive_forecast))

print("\n--- Model Comparison ---")
print("ARIMA MAE:", round(mae, 2))
print("Seasonal-naive MAE:", round(naive_mae, 2))
print("ARIMA RMSE:", round(rmse, 2))
print("Seasonal-naive RMSE:", round(naive_rmse, 2))

# ==========================================
# 5. Visualization
# ==========================================
plt.figure(figsize=(14, 6))
plt.plot(train.index, train["Sales"], label="Training Sales", color="blue", alpha=0.6)
plt.plot(test.index, test["Sales"], label="Actual Test Sales", color="green", linewidth=2)
plt.plot(forecast.index, forecast, label="ARIMA Forecast", color="red", linestyle="--")
plt.plot(test.index, seasonal_naive_forecast, label="Seasonal-Naive Forecast", color="orange", linestyle=":")
plt.fill_between(
    confidence_intervals.index,
    confidence_intervals.iloc[:, 0],
    confidence_intervals.iloc[:, 1],
    color="red",
    alpha=0.1,
    label="ARIMA Confidence Interval"
)
plt.title("Retail Demand Forecasting: ARIMA vs. Seasonal-Naive")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.show()
