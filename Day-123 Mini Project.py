# Part 3 — Mini project: Reliable retail forecasting
# Build a model-selection report containing:
# - [ ] SARIMA performance for each of the four folds.
# - [ ] Seasonal-naive performance for each fold.
# - [ ] Average MAE and RMSE for each model.
# - [ ] A chart comparing fold-level MAE.
# - [ ] A recommendation for which model to investigate for deployment.
# Business questions
# 1. Why is average cross-validation MAE more informative than one test-set MAE?
# 2. If SARIMA wins three folds but loses one badly, what should you investigate?
# 3. How could an expanding window become less useful if customer behavior changes rapidly?
# 4. Why should a final test set remain untouched during model selection?
# Part 4 — Advanced challenge 🔥
# Compare two approaches:
# - Expanding window: use all available historical observations for each fold.
# - Sliding window: use only the most recent 120 observations for each fold.
# Keep the same four 14-day test periods, model specification, and metrics.

# Then answer: does using more historical data improve forecasting accuracy, or does recent history provide a better signal?

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# --- Step 1: Generate sales data ---
np.random.seed(42)
n = 240
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")
trend = np.linspace(1000, 1600, n)
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
seasonality = weekday_effects[dates.dayofweek]
noise = np.random.normal(0, 50, n)
sales = trend + seasonality + noise

df = pd.DataFrame({"Date": dates, "Sales": sales}).set_index("Date")

initial_train_size = 120
test_size = 14
n_splits = 4

# --- Part 3: Evaluate SARIMA & Seasonal Naive across folds ---
sarima_results = []
naive_results = []

for fold in range(n_splits):
    train_end = initial_train_size + fold * test_size
    test_end = train_end + test_size
    train = df["Sales"].iloc[:train_end]
    test = df["Sales"].iloc[train_end:test_end]
    
    # SARIMA Model
    model = SARIMAX(
        train,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, 7),
        enforce_stationarity=False,
        enforce_invertibility=False
    )
    model_fit = model.fit(disp=False)
    forecast_sarima = model_fit.get_forecast(steps=len(test)).predicted_mean
    
    sarima_results.append({
        "Fold": fold + 1,
        "MAE": mean_absolute_error(test, forecast_sarima),
        "RMSE": np.sqrt(mean_squared_error(test, forecast_sarima))
    })
    
    # Seasonal Naive Model
    last_week = train.iloc[-7:].to_numpy()
    forecast_naive = np.tile(last_week, 2)[:len(test)]
    
    naive_results.append({
        "Fold": fold + 1,
        "MAE": mean_absolute_error(test, forecast_naive),
        "RMSE": np.sqrt(mean_squared_error(test, forecast_naive))
    })

sarima_df = pd.DataFrame(sarima_results)
naive_df = pd.DataFrame(naive_results)

print("=== PART 3: MODEL-SELECTION REPORT ===")
print("\nSARIMA Performance:")
print(sarima_df.to_string(index=False))
print("\nSeasonal Naive Performance:")
print(naive_df.to_string(index=False))

comparison = pd.DataFrame({
    "Model": ["SARIMA", "Seasonal Naive"],
    "Average_MAE": [sarima_df["MAE"].mean(), naive_df["MAE"].mean()],
    "Average_RMSE": [sarima_df["RMSE"].mean(), naive_df["RMSE"].mean()]
})
print("\nOverall Average Performance:")
print(comparison.round(2).to_string(index=False))

# Chart comparing fold-level MAE
plt.figure(figsize=(10, 5))
plt.plot(sarima_df["Fold"], sarima_df["MAE"], marker='o', label='SARIMA MAE', linewidth=2)
plt.plot(naive_df["Fold"], naive_df["MAE"], marker='s', label='Seasonal Naive MAE', linewidth=2)
plt.title("Fold-Level MAE Comparison: SARIMA vs. Seasonal Naive")
plt.xlabel("Fold")
plt.ylabel("Mean Absolute Error (MAE)")
plt.xticks([1, 2, 3, 4])
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend()
plt.tight_layout()
plt.show()


# --- Part 4: Advanced Challenge — Sliding Window vs. Expanding Window ---
sliding_results = []

for fold in range(n_splits):
    train_end = initial_train_size + fold * test_size
    test_end = train_end + test_size
    
    # Sliding window: keep fixed window size of 120 ending at train_end
    train = df["Sales"].iloc[train_end - initial_train_size : train_end]
    test = df["Sales"].iloc[train_end:test_end]
    
    model = SARIMAX(
        train,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, 7),
        enforce_stationarity=False,
        enforce_invertibility=False
    )
    model_fit = model.fit(disp=False)
    forecast_sliding = model_fit.get_forecast(steps=len(test)).predicted_mean
    
    sliding_results.append({
        "Fold": fold + 1,
        "MAE": mean_absolute_error(test, forecast_sliding),
        "RMSE": np.sqrt(mean_squared_error(test, forecast_sliding))
    })

sliding_df = pd.DataFrame(sliding_results)

print("\n=== PART 4: ADVANCED CHALLENGE (Sliding Window SARIMA) ===")
print(sliding_df.to_string(index=False))

challenge_comparison = pd.DataFrame({
    "Window Strategy": ["Expanding Window", "Sliding Window"],
    "Average_MAE": [sarima_df["MAE"].mean(), sliding_df["MAE"].mean()],
    "Average_RMSE": [sarima_df["RMSE"].mean(), sliding_df["RMSE"].mean()]
})
print("\nStrategy Comparison:")
print(challenge_comparison.round(2).to_string(index=False))
