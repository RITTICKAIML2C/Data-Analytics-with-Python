# Exercise 1: Generate the dataset
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)n = 240dates = pd.date_range(    start="2026-01-01",    periods=n,    freq="D")trend = np.linspace(1000, 1600, n)weekday_effects = np.array([    -100, -80, -50, 0, 50, 250, 200])weekly_seasonality = weekday_effects[dates.dayofweek]noise = np.random.normal(0, 50, n)sales = trend + weekly_seasonality + noisedf = pd.DataFrame({    "Date": dates,    "Sales": sales}).set_index("Date")df["Sales"].plot(figsize=(14, 5), title="Daily Retail Sales")plt.ylabel("Sales")plt.tight_layout()plt.show()



# Questions:
# 1. How many observations are present?
# 2. Which days have the largest positive seasonal effects?
# 3. Why is this dataset suitable for testing seasonal forecasting?
# Exercise 2: Split chronologically
# train = df.iloc[:200]test = df.iloc[200:]print("Training:", len(train))print("Testing:", len(test))print("Training ends:", train.index[-1])print("Testing starts:", test.index[0])



# Keep the test period untouched while fitting the model.
# Exercise 3: Fit a SARIMA model
# Install statsmodels if needed:
# # pip install statsmodels



# Then fit the model:
# from statsmodels.tsa.statespace.sarimax import SARIMAXmodel = SARIMAX(    train["Sales"],    order=(1, 1, 1),    seasonal_order=(1, 1, 1, 7),    enforce_stationarity=False,    enforce_invertibility=False)model_fit = model.fit(disp=False)print(model_fit.summary())



# This uses non-seasonal order (1, 1, 1) and seasonal order (1, 1, 1, 7). Treat it as a starting model, not a guaranteed optimum.
# Exercise 4: Forecast the test period
# forecast_result = model_fit.get_forecast(    steps=len(test))forecast = pd.Series(    forecast_result.predicted_mean.to_numpy(),    index=test.index)confidence_intervals = forecast_result.conf_int()confidence_intervals.index = test.indexresults = pd.DataFrame({    "Actual": test["Sales"],    "SARIMA_Forecast": forecast})print(results.head(10))



# Plot the forecast:
# plt.figure(figsize=(14, 6))plt.plot(    train.index, train["Sales"],    label="Training Sales")plt.plot(    test.index, test["Sales"],    label="Actual Test Sales")plt.plot(    forecast.index, forecast,    linestyle="--",    label="SARIMA Forecast")plt.fill_between(    confidence_intervals.index,    confidence_intervals.iloc[:, 0],    confidence_intervals.iloc[:, 1],    alpha=0.2,    label="Forecast Confidence Interval")plt.title("SARIMA Sales Forecast")plt.xlabel("Date")plt.ylabel("Sales")plt.legend()plt.tight_layout()plt.show()



# Exercise 5: Evaluate the model
# from sklearn.metrics import mean_absolute_error, mean_squared_errormae = mean_absolute_error(    results["Actual"],    results["SARIMA_Forecast"])rmse = np.sqrt(    mean_squared_error(        results["Actual"],        results["SARIMA_Forecast"]    ))mape = (    np.abs(        (results["Actual"] - results["SARIMA_Forecast"])        / results["Actual"]    ).mean() * 100)print("SARIMA MAE:", round(mae, 2))print("SARIMA RMSE:", round(rmse, 2))print("SARIMA MAPE:", round(mape, 2), "%")



# Questions:
# 1. What do your three metrics indicate?
# 2. Is SARIMA more accurate than the ARIMA model from Day 121?
# 3. Why must you evaluate both models on the same test period?
# 4. Does modeling seasonality guarantee better forecasts?
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# ==========================================
# Exercise 1: Generate the dataset
# ==========================================
np.random.seed(42)
n = 240
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")

trend = np.linspace(1000, 1600, n)
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
weekly_seasonality = weekday_effects[dates.dayofweek]
noise = np.random.normal(0, 50, n)

sales = trend + weekly_seasonality + noise

df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
}).set_index("Date")

# Plot full dataset
df["Sales"].plot(figsize=(14, 5), title="Daily Retail Sales")
plt.ylabel("Sales")
plt.tight_layout()
plt.show()


# ==========================================
# Exercise 2: Split chronologically
# ==========================================
train = df.iloc[:200]
test = df.iloc[200:]

print("--- Data Split ---")
print("Training observations:", len(train))
print("Testing observations:", len(test))
print("Training ends:", train.index[-1].strftime("%Y-%m-%d"))
print("Testing starts:", test.index[0].strftime("%Y-%m-%d"))
print()


# ==========================================
# Exercise 3: Fit a SARIMA model
# ==========================================
model = SARIMAX(
    train["Sales"],
    order=(1, 1, 1),
    seasonal_order=(1, 1, 1, 7),
    enforce_stationarity=False,
    enforce_invertibility=False
)
model_fit = model.fit(disp=False)
print("--- SARIMA Model Summary ---")
print(model_fit.summary())
print()


# ==========================================
# Exercise 4: Forecast the test period
# ==========================================
forecast_result = model_fit.get_forecast(steps=len(test))
forecast = pd.Series(
    forecast_result.predicted_mean.to_numpy(),
    index=test.index
)
confidence_intervals = forecast_result.conf_int()
confidence_intervals.index = test.index

results = pd.DataFrame({
    "Actual": test["Sales"],
    "SARIMA_Forecast": forecast
})

print("--- First 10 Forecast Results ---")
print(results.head(10))
print()

# Plot forecast vs actuals with confidence intervals
plt.figure(figsize=(14, 6))
plt.plot(train.index, train["Sales"], label="Training Sales")
plt.plot(test.index, test["Sales"], label="Actual Test Sales")
plt.plot(forecast.index, forecast, linestyle="--", label="SARIMA Forecast", color="orange")
plt.fill_between(
    confidence_intervals.index,
    confidence_intervals.iloc[:, 0],
    confidence_intervals.iloc[:, 1],
    alpha=0.2,
    color="orange",
    label="Forecast Confidence Interval"
)
plt.title("SARIMA Sales Forecast")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.show()


# ==========================================
# Exercise 5: Evaluate the model
# ==========================================
mae = mean_absolute_error(results["Actual"], results["SARIMA_Forecast"])
rmse = np.sqrt(mean_squared_error(results["Actual"], results["SARIMA_Forecast"]))
mape = (np.abs((results["Actual"] - results["SARIMA_Forecast"]) / results["Actual"]).mean() * 100)

print("--- Model Evaluation Metrics ---")
print("SARIMA MAE:", round(mae, 2))
print("SARIMA RMSE:", round(rmse, 2))
print("SARIMA MAPE:", round(mape, 2), "%")
