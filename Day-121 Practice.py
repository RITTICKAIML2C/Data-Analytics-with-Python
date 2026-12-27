# Exercise 1: Generate a sales dataset
# Run this complete code to generate 240 days of daily sales with an upward trend, weekly seasonality, and random noise.
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)n = 240dates = pd.date_range(    start="2026-01-01",    periods=n,    freq="D")trend = np.linspace(1000, 1600, n)weekday_effects = np.array([    -100, -80, -50, 0, 50, 250, 200])weekly_seasonality = weekday_effects[dates.dayofweek]noise = np.random.normal(0, 50, n)sales = trend + weekly_seasonality + noisedf = pd.DataFrame({    "Date": dates,    "Sales": sales})df = df.set_index("Date")print(df.head())print(df.describe())



# Questions:
# 1. How many observations are present?
# 2. What is the overall trend?
# 3. Why should we preserve the chronological order when forecasting?
# Exercise 2: Split the data chronologically
# For forecasting, don't randomly shuffle the data into training and testing sets.

# Use the first 200 days for training and the final 40 days for testing.
# train = df.iloc[:200]test = df.iloc[200:]print("Training observations:", len(train))print("Testing observations:", len(test))print("Training ends:", train.index[-1])print("Testing starts:", test.index[0])



# This mimics a realistic situation: you use past data to predict a future period.
# Exercise 3: Train an ARIMA model
# Install statsmodels if necessary:
# pip install statsmodels


# Then fit the model.
# from statsmodels.tsa.arima.model import ARIMAmodel = ARIMA(    train["Sales"],    order=(1, 1, 1))model_fit = model.fit()print(model_fit.summary())



# The (1, 1, 1) specification is a starting point for learning, not necessarily the best model for this dataset.
# Exercise 4: Forecast the test period
# forecast_result = model_fit.get_forecast(    steps=len(test))forecast = forecast_result.predicted_meanconfidence_intervals = forecast_result.conf_int()forecast.index = test.indexconfidence_intervals.index = test.indexresults = pd.DataFrame({    "Actual": test["Sales"],    "Forecast": forecast})print(results.head(10))



# Visualize actual versus forecast sales.
# plt.figure(figsize=(14, 6))plt.plot(    train.index,    train["Sales"],    label="Training Sales")plt.plot(    test.index,    test["Sales"],    label="Actual Test Sales")plt.plot(    forecast.index,    forecast,    label="ARIMA Forecast")plt.fill_between(    confidence_intervals.index,    confidence_intervals.iloc[:, 0],    confidence_intervals.iloc[:, 1],    alpha=0.2,    label="Forecast Confidence Interval")plt.title("ARIMA Sales Forecast")plt.xlabel("Date")plt.ylabel("Sales")plt.legend()plt.tight_layout()plt.show()



# Exercise 5: Evaluate forecast accuracy
# from sklearn.metrics import (    mean_absolute_error,    mean_squared_error)mae = mean_absolute_error(    results["Actual"],    results["Forecast"])rmse = np.sqrt(    mean_squared_error(        results["Actual"],        results["Forecast"]    ))mape = (    np.abs(        (results["Actual"] - results["Forecast"])        / results["Actual"]    ).mean() * 100)print("MAE:", round(mae, 2))print("RMSE:", round(rmse, 2))print("MAPE:", round(mape, 2), "%")



# Questions:
# 1. What do your MAE, RMSE, and MAPE values tell you?
# 2. Why might RMSE be greater than MAE?
# 3. Does a good fit on training data guarantee accurate future forecasts?
# 4. Why might ARIMA struggle with the weekly seasonality in this dataset?

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.arima.model import ARIMA
from sklearn.metrics import mean_absolute_error, mean_squared_error

# ==========================================
# Exercise 1: Generate a sales dataset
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

print("--- Dataset Head ---")
print(df.head())
print("\n--- Dataset Summary ---")
print(df.describe())

# ==========================================
# Exercise 2: Split the data chronologically
# ==========================================
train = df.iloc[:200]
test = df.iloc[200:]

print("\nTraining observations:", len(train))
print("Testing observations:", len(test))
print("Training ends:", train.index[-1].strftime("%Y-%m-%d"))
print("Testing starts:", test.index[0].strftime("%Y-%m-%d"))

# ==========================================
# Exercise 3: Train an ARIMA model
# ==========================================
# Note: Ensure statsmodels is installed via `pip install statsmodels`
model = ARIMA(train["Sales"], order=(1, 1, 1))
model_fit = model.fit()

print("\n--- ARIMA Model Summary ---")
print(model_fit.summary())

# ==========================================
# Exercise 4: Forecast the test period
# ==========================================
forecast_result = model_fit.get_forecast(steps=len(test))
forecast = forecast_result.predicted_mean
confidence_intervals = forecast_result.conf_int()

forecast.index = test.index
confidence_intervals.index = test.index

results = pd.DataFrame({
    "Actual": test["Sales"],
    "Forecast": forecast
})

print("\n--- Forecast Results Head ---")
print(results.head(10))

# Visualize actual versus forecast sales
plt.figure(figsize=(14, 6))
plt.plot(train.index, train["Sales"], label="Training Sales", color="blue")
plt.plot(test.index, test["Sales"], label="Actual Test Sales", color="green")
plt.plot(forecast.index, forecast, label="ARIMA Forecast", color="red", linestyle="--")
plt.fill_between(
    confidence_intervals.index,
    confidence_intervals.iloc[:, 0],
    confidence_intervals.iloc[:, 1],
    color="red",
    alpha=0.15,
    label="Forecast Confidence Interval"
)
plt.title("ARIMA Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.show()

# ==========================================
# Exercise 5: Evaluate forecast accuracy
# ==========================================
mae = mean_absolute_error(results["Actual"], results["Forecast"])
rmse = np.sqrt(mean_squared_error(results["Actual"], results["Forecast"]))
mape = (np.abs((results["Actual"] - results["Forecast"]) / results["Actual"]).mean()) * 100

print("\n--- Evaluation Metrics ---")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))
print("MAPE:", round(mape, 2), "%")
