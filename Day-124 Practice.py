# Step 1 — Generate the dataset
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)n = 240dates = pd.date_range(    start="2026-01-01",    periods=n,    freq="D")trend = np.linspace(1000, 1600, n)weekly_pattern = np.array([    -100, -80, -50, 0, 50, 250, 200])seasonality = np.tile(    weekly_pattern,    n // 7 + 1)[:n]noise = np.random.normal(0, 50, n)sales = trend + seasonality + noisedf = pd.DataFrame({    "Date": dates,    "Sales": sales})df.set_index("Date", inplace=True)



# Step 2 — Train SARIMA and generate forecasts
# from statsmodels.tsa.statespace.sarimax import SARIMAXtrain = df.iloc[:200]test = df.iloc[200:]model = SARIMAX(    train["Sales"],    order=(1, 1, 1),    seasonal_order=(1, 1, 1, 7),    enforce_stationarity=False,    enforce_invertibility=False)model_fit = model.fit(disp=False)forecast_result = model_fit.get_forecast(    steps=len(test))forecast = forecast_result.predicted_meanintervals = forecast_result.conf_int()lower = intervals.iloc[:, 0]upper = intervals.iloc[:, 1]



# Step 3 — Calculate forecasting metrics
# from sklearn.metrics import (    mean_absolute_error,    mean_squared_error)actual = test["Sales"]mae = mean_absolute_error(actual, forecast)rmse = np.sqrt(    mean_squared_error(actual, forecast))mape = np.mean(    np.abs((actual - forecast) / actual)) * 100mfe = np.mean(actual - forecast)print("MAE:", mae)print("RMSE:", rmse)print("MAPE:", mape)print("Mean Forecast Error:", mfe)



# Step 4 — Prediction interval coverage
# inside_interval = (    (actual >= lower) &    (actual <= upper))coverage = inside_interval.mean() * 100print("Prediction Interval Coverage:", coverage, "%")



# Step 5 — Rolling forecast bias
# errors = actual - forecastrolling_bias = errors.rolling(    window=7).mean()print(rolling_bias.tail(10))



# Step 6 — Forecast visualization
# plt.figure(figsize=(14, 6))plt.plot(    train.index,    train["Sales"],    label="Training Data")plt.plot(    test.index,    actual,    label="Actual Sales")plt.plot(    forecast.index,    forecast,    label="Forecast")plt.fill_between(    forecast.index,    lower,    upper,    alpha=0.2,    label="95% Prediction Interval")plt.title("SARIMA Forecast with Prediction Intervals")plt.xlabel("Date")plt.ylabel("Sales")plt.legend()plt.grid(True)plt.show()



# Step 7 — Bias monitoring visualization
# plt.figure(figsize=(14, 5))plt.plot(    rolling_bias.index,    rolling_bias,    label="7-Day Rolling Bias")plt.axhline(    0,    linestyle="--",    label="Zero Bias")plt.title("Forecast Bias Monitoring")plt.xlabel("Date")plt.ylabel("Rolling Mean Error")plt.legend()plt.grid(True)plt.show()

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# Step 1 — Generate the dataset
np.random.seed(42)
n = 240
dates = pd.date_range(
    start="2026-01-01",
    periods=n,
    freq="D"
)
trend = np.linspace(1000, 1600, n)
weekly_pattern = np.array([-100, -80, -50, 0, 50, 250, 200])
seasonality = np.tile(weekly_pattern, n // 7 + 1)[:n]
noise = np.random.normal(0, 50, n)
sales = trend + seasonality + noise

df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
})
df.set_index("Date", inplace=True)

# Step 2 — Train SARIMA and generate forecasts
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

# Step 3 — Calculate forecasting metrics
actual = test["Sales"]
mae = mean_absolute_error(actual, forecast)
rmse = np.sqrt(mean_squared_error(actual, forecast))
mape = np.mean(np.abs((actual - forecast) / actual)) * 100
mfe = np.mean(actual - forecast)

print("MAE:", mae)
print("RMSE:", rmse)
print("MAPE:", mape)
print("Mean Forecast Error:", mfe)

# Step 4 — Prediction interval coverage
inside_interval = ((actual >= lower) & (actual <= upper))
coverage = inside_interval.mean() * 100
print("Prediction Interval Coverage:", coverage, "%")

# Step 5 — Rolling forecast bias
errors = actual - forecast
rolling_bias = errors.rolling(window=7).mean()
print("\nRolling Bias Tail (10 days):")
print(rolling_bias.tail(10))

# Step 6 — Forecast visualization
plt.figure(figsize=(14, 6))
plt.plot(train.index, train["Sales"], label="Training Data")
plt.plot(test.index, actual, label="Actual Sales")
plt.plot(forecast.index, forecast, label="Forecast")
plt.fill_between(
    forecast.index,
    lower,
    upper,
    alpha=0.2,
    label="95% Prediction Interval"
)
plt.title("SARIMA Forecast with Prediction Intervals")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.grid(True)
plt.show()

# Step 7 — Bias monitoring visualization
plt.figure(figsize=(14, 5))
plt.plot(rolling_bias.index, rolling_bias, label="7-Day Rolling Bias")
plt.axhline(0, linestyle="--", color="gray", label="Zero Bias")
plt.title("Forecast Bias Monitoring")
plt.xlabel("Date")
plt.ylabel("Rolling Mean Error")
plt.legend()
plt.grid(True)
plt.show()
