# Part 3 — Mini project: Retail demand forecasting
# Your task is to build a short report comparing ARIMA, SARIMA, and seasonal naive.

# Your report should include:
# - [ ] A comparison table of MAE, RMSE, and MAPE.
# - [ ] A chart showing actual sales and all three forecasts.
# - [ ] Identification of the model with the lowest test-set MAE.
# - [ ] A business recommendation for inventory planning.
# - [ ] One limitation of the selected model.
# For the seasonal-naive benchmark, use the last seven training observations and repeat that weekly pattern across the test horizon, as you did on Day 121.

# Business questions
# 1. If SARIMA improves average accuracy, would you immediately deploy it?
# 2. What could happen if the forecast misses an unusually strong sales weekend?
# 3. How would you explain forecast uncertainty to an inventory manager?
# 4. Why should you monitor forecast errors after deployment?
# Part 4 — Advanced challenge 🔥
# Try these seasonal orders and compare their test-set MAE:
# candidate_orders = [    (1, 0, 0, 7),    (1, 1, 0, 7),    (1, 1, 1, 7)]



# For each candidate, use it as the seasonal_order tuple in SARIMAX, while keeping order=(1, 1, 1) fixed. Record the MAE and RMSE for each model.

# Choose the best model using test accuracy for this exercise, but remember that repeatedly tuning against the same test set can overfit your model-selection process. For a more rigorous workflow, tune using a validation period or rolling time-series cross-validation, then reserve a final test period.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# ==========================================
# 1. Generate Dataset & Split
# ==========================================
np.random.seed(42)
n = 240
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")

trend = np.linspace(1000, 1600, n)
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
weekly_seasonality = weekday_effects[dates.dayofweek]
noise = np.random.normal(0, 50, n)

sales = trend + weekly_seasonality + noise
df = pd.DataFrame({"Date": dates, "Sales": sales}).set_index("Date")

train = df.iloc[:200]
test = df.iloc[200:]

# ==========================================
# 2. Benchmark 1: Seasonal Naive
# ==========================================
last_week = train["Sales"].iloc[-7:].to_numpy()
seasonal_naive_pred = np.tile(last_week, int(np.ceil(len(test) / 7)))[:len(test)]
sn_forecast = pd.Series(seasonal_naive_pred, index=test.index)

sn_mae = mean_absolute_error(test["Sales"], sn_forecast)
sn_rmse = np.sqrt(mean_squared_error(test["Sales"], sn_forecast))
sn_mape = (np.abs((test["Sales"] - sn_forecast) / test["Sales"]).mean() * 100)

# ==========================================
# 3. Benchmark 2: Non-Seasonal ARIMA
# ==========================================
arima_model = SARIMAX(train["Sales"], order=(1, 1, 1), enforce_stationarity=False, enforce_invertibility=False)
arima_fit = arima_model.fit(disp=False)
arima_forecast = arima_fit.get_forecast(steps=len(test)).predicted_mean

arima_mae = mean_absolute_error(test["Sales"], arima_forecast)
arima_rmse = np.sqrt(mean_squared_error(test["Sales"], arima_forecast))
arima_mape = (np.abs((test["Sales"] - arima_forecast) / test["Sales"]).mean() * 100)

# ==========================================
# 4. Standard SARIMA (from earlier exercises)
# ==========================================
sarima_model = SARIMAX(train["Sales"], order=(1, 1, 1), seasonal_order=(1, 1, 1, 7), enforce_stationarity=False, enforce_invertibility=False)
sarima_fit = sarima_model.fit(disp=False)
sarima_forecast = sarima_fit.get_forecast(steps=len(test)).predicted_mean

sarima_mae = mean_absolute_error(test["Sales"], sarima_forecast)
sarima_rmse = np.sqrt(mean_squared_error(test["Sales"], sarima_forecast))
sarima_mape = (np.abs((test["Sales"] - sarima_forecast) / test["Sales"]).mean() * 100)

# Print Comparison Table
comparison_df = pd.DataFrame({
    "Model": ["Seasonal Naive", "ARIMA(1,1,1)", "SARIMA(1,1,1)(1,1,1,7)"],
    "MAE": [round(sn_mae, 2), round(arima_mae, 2), round(sarima_mae, 2)],
    "RMSE": [round(sn_rmse, 2), round(arima_rmse, 2), round(sarima_rmse, 2)],
    "MAPE (%)": [round(sn_mape, 2), round(arima_mape, 2), round(sarima_mape, 2)]
})
print("--- Part 3 Model Comparison ---")
print(comparison_df.to_string(index=False))
print()

# ==========================================
# 5. Part 4: Advanced Challenge Candidates
# ==========================================
candidate_orders = [
    (1, 0, 0, 7),
    (1, 1, 0, 7),
    (1, 1, 1, 7)
]

candidate_results = []
for s_order in candidate_orders:
    m = SARIMAX(train["Sales"], order=(1, 1, 1), seasonal_order=s_order, enforce_stationarity=False, enforce_invertibility=False)
    m_fit = m.fit(disp=False)
    pred = m_fit.get_forecast(steps=len(test)).predicted_mean
    
    mae = mean_absolute_error(test["Sales"], pred)
    rmse = np.sqrt(mean_squared_error(test["Sales"], pred))
    candidate_results.append({
        "Seasonal Order": str(s_order),
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2)
    })

print("--- Part 4 Advanced Challenge Results ---")
print(pd.DataFrame(candidate_results).to_string(index=False))

# ==========================================
# 6. Plotting All Forecasts
# ==========================================
plt.figure(figsize=(14, 6))
plt.plot(train.index, train["Sales"], label="Training Sales", color="gray", alpha=0.7)
plt.plot(test.index, test["Sales"], label="Actual Test Sales", color="black", linewidth=2)
plt.plot(test.index, sn_forecast, label="Seasonal Naive", linestyle=":")
plt.plot(test.index, arima_forecast, label="ARIMA (1,1,1)", linestyle="-.")
plt.plot(test.index, sarima_forecast, label="SARIMA (1,1,1,7)", linestyle="--", color="orange")

plt.title("Retail Demand Forecasting: Model Comparison")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.tight_layout()
plt.show()
