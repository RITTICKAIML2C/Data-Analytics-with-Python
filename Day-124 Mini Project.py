# 3. Mini project — Retail Forecast Performance Monitoring
# Day 124 Project
# Imagine you are a Data Analyst at an e-commerce company.

# The management team wants to know whether its sales forecasting model is reliable enough for inventory planning.

# Your job is to create a forecasting performance monitoring report.

# Your project must include:
# 1. Generate the 240-day sales dataset.
# 2. Train the SARIMA model using the first 200 days.
# 3. Forecast the remaining 40 days.
# 4. Calculate MAE, RMSE, MAPE, and MFE.
# 5. Calculate 95% prediction interval coverage.
# 6. Identify days when actual sales fall outside the prediction interval.
# 7. Calculate 7-day rolling forecast bias.
# 8. Plot actual sales against forecast sales with prediction intervals.
# 9. Plot rolling forecast bias.
# 10. Create a final business monitoring report.
# Business questions
# Answer these after completing your project:
# 1. Is the forecasting model underpredicting or overpredicting sales?
# 2. What does a positive MFE indicate?
# 3. Is the prediction interval coverage close to the expected 95%?
# 4. Why might actual sales fall outside prediction intervals?
# 5. What business risks occur when a model consistently underpredicts sales?
# 6. Why should we monitor rolling forecast bias instead of relying only on MAE?
# 7. Would you recommend this model for inventory planning? Explain your decision.

# 4. Advanced challenge
# Create a monitoring alert system:
# - Alert if 7-day rolling bias exceeds +50.
# - Alert if 7-day rolling bias falls below -50.
# - Alert if prediction interval coverage is below 90%.
# - Identify the dates with the largest absolute forecast errors.
# Your final output should resemble a real forecasting monitoring dashboard.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. Generate the 240-day sales dataset
np.random.seed(42)
n = 240
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")
trend = np.linspace(1000, 1600, n)
weekly_pattern = np.array([-100, -80, -50, 0, 50, 250, 200])
seasonality = np.tile(weekly_pattern, n // 7 + 1)[:n]
noise = np.random.normal(0, 50, n)
sales = trend + seasonality + noise

df = pd.DataFrame({"Date": dates, "Sales": sales})
df.set_index("Date", inplace=True)

# 2 & 3. Train SARIMA and Forecast
train = df.iloc[:200]
test = df.iloc[200:]

model = SARIMAX(
    train["Sales"],
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 7),
    enforce_stationarity=False,
    enforce_invertibility=False
)
model_fit = model.fit(disp=False)
forecast_result = model_fit.get_forecast(steps=len(test))
forecast = forecast_result.predicted_mean
intervals = forecast_result.conf_int()
lower = intervals.iloc[:, 0]
upper = intervals.iloc[:, 1]
actual = test["Sales"]

# 4. Calculate metrics
mae = mean_absolute_error(actual, forecast)
rmse = np.sqrt(mean_squared_error(actual, forecast))
mape = np.mean(np.abs((actual - forecast) / actual)) * 100
mfe = np.mean(actual - forecast)

# 5 & 6. Prediction Interval Coverage & Outliers
inside_interval = ((actual >= lower) & (actual <= upper))
coverage = inside_interval.mean() * 100
outside_dates = actual[~inside_interval].index

# 7. Rolling forecast bias & Advanced Alerts
errors = actual - forecast
rolling_bias = errors.rolling(window=7).mean()
abs_errors = np.abs(errors)
largest_errors = abs_errors.nlargest(5)

# Alert status checks
max_bias = rolling_bias.max()
min_bias = rolling_bias.min()
alert_bias_high = max_bias > 50
alert_bias_low = min_bias < -50
alert_coverage = coverage < 90

print("==========================================")
print(" RETAIL FORECAST PERFORMANCE DASHBOARD")
print("==========================================")
print(f"MAE: {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"MAPE: {mape:.2f}%")
print(f"Mean Forecast Error (MFE): {mfe:.2f}")
print(f"Prediction Interval Coverage: {coverage:.1f}%")
print(f"Out-of-Interval Dates: {[d.strftime('%Y-%m-%d') for d in outside_dates]}")
print("\n--- MONITORING ALERTS ---")
print(f"Alert (> +50 Rolling Bias): {'TRIGGERED (Max: ' + str(round(max_bias, 2)) + ')' if alert_bias_high else 'OK'}")
print(f"Alert (< -50 Rolling Bias): {'TRIGGERED (Min: ' + str(round(min_bias, 2)) + ')' if alert_bias_low else 'OK'}")
print(f"Alert (Coverage < 90%): {'TRIGGERED' if alert_coverage else 'OK'}")

print("\n--- TOP 5 LARGEST ABSOLUTE ERRORS ---")
for d, val in largest_errors.items():
    print(f"  {d.strftime('%Y-%m-%d')}: Error = {val:.2f}")

# 8 & 9. Visualizations
fig, axes = plt.subplots(2, 1, figsize=(14, 10))

# Forecast vs Actuals
axes[0].plot(train.index, train["Sales"], label="Training Data", color="blue")
axes[0].plot(test.index, actual, label="Actual Sales", color="black")
axes[0].plot(forecast.index, forecast, label="Forecast", color="orange")
axes[0].fill_between(forecast.index, lower, upper, alpha=0.2, color="orange", label="95% Prediction Interval")
axes[0].scatter(outside_dates, actual[outside_dates], color="red", zorder=5, label="Outside Interval")
axes[0].set_title("SARIMA Forecast Dashboard — Actual vs Forecast")
axes[0].set_ylabel("Sales")
axes[0].legend()
axes[0].grid(True)

# Rolling Bias Monitoring
axes[1].plot(rolling_bias.index, rolling_bias, label="7-Day Rolling Bias", color="purple")
axes[1].axhline(0, linestyle="--", color="gray", label="Zero Bias")
axes[1].axhline(50, linestyle=":", color="red", label="Upper Threshold (+50)")
axes[1].axhline(-50, linestyle=":", color="red", label="Lower Threshold (-50)")
axes[1].set_title("Forecast Bias Monitoring & Alert Thresholds")
axes[1].set_xlabel("Date")
axes[1].set_ylabel("Rolling Mean Error")
axes[1].legend()
axes[1].grid(True)

plt.tight_layout()
plt.show()
