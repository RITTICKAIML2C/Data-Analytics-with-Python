# Exercise 1: Generate sales data
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)n = 240dates = pd.date_range(    start="2026-01-01",    periods=n,    freq="D")trend = np.linspace(1000, 1600, n)weekday_effects = np.array([    -100, -80, -50, 0, 50, 250, 200])seasonality = weekday_effects[dates.dayofweek]noise = np.random.normal(0, 50, n)sales = trend + seasonality + noisedf = pd.DataFrame({    "Date": dates,    "Sales": sales}).set_index("Date")df["Sales"].plot(figsize=(14, 5), title="Daily Retail Sales")plt.tight_layout()plt.show()



# Questions:
# 1. How many observations are in the dataset?
# 2. Why must each validation fold preserve chronological order?
# 3. Why could a model perform well on one test period but poorly on another?
# Exercise 2: Create expanding-window splits
# We'll use the first 120 observations as the initial training window, then evaluate four successive 14-day periods.
# initial_train_size = 120test_size = 14n_splits = 4for fold in range(n_splits):    train_end = initial_train_size + fold * test_size    test_end = train_end + test_size    train = df.iloc[:train_end]    test = df.iloc[train_end:test_end]    print(f"\nFold {fold + 1}")    print("Training size:", len(train))    print("Testing size:", len(test))    print("Training ends:", train.index[-1].date())    print("Testing starts:", test.index[0].date())    print("Testing ends:", test.index[-1].date())



# This creates four consecutive validation periods without using future observations to train earlier folds.
# Exercise 3: Evaluate SARIMA across folds
# Use the SARIMA configuration from Day 122.
# from statsmodels.tsa.statespace.sarimax import SARIMAXfrom sklearn.metrics import mean_absolute_error, mean_squared_errorfold_results = []initial_train_size = 120test_size = 14n_splits = 4for fold in range(n_splits):    train_end = initial_train_size + fold * test_size    test_end = train_end + test_size    train = df["Sales"].iloc[:train_end]    test = df["Sales"].iloc[train_end:test_end]    model = SARIMAX(        train,        order=(1, 1, 1),        seasonal_order=(1, 1, 1, 7),        enforce_stationarity=False,        enforce_invertibility=False    )    model_fit = model.fit(disp=False)    forecast = model_fit.get_forecast(        steps=len(test)    ).predicted_mean    mae = mean_absolute_error(test, forecast)    rmse = np.sqrt(mean_squared_error(test, forecast))    fold_results.append({        "Fold": fold + 1,        "Train_Size": len(train),        "MAE": mae,



# Questions:
# 1. Which fold has the lowest MAE?
# 2. Which fold has the highest RMSE?
# 3. Does the error stay consistent as the training window expands?
# 4. Why might forecast performance change over time?
# Exercise 4: Compare against seasonal naive
# naive_results = []for fold in range(4):    train_end = 120 + fold * 14    test_end = train_end + 14    train = df["Sales"].iloc[:train_end]    test = df["Sales"].iloc[train_end:test_end]    last_week = train.iloc[-7:].to_numpy()    forecast = np.tile(last_week, 2)[:len(test)]    naive_results.append({        "Fold": fold + 1,        "MAE": mean_absolute_error(test, forecast),        "RMSE": np.sqrt(mean_squared_error(test, forecast))    })naive_df = pd.DataFrame(naive_results)comparison = pd.DataFrame({    "Model": ["SARIMA", "Seasonal Naive"],    "Average_MAE": [        fold_df["MAE"].mean(),        naive_df["MAE"].mean()    ],    "Average_RMSE": [        fold_df["RMSE"].mean(),        naive_df["RMSE"].mean()    ]})print(comparison.round(2))



# This makes the comparison more robust than evaluating only one 40-day test period.

# Note that this seasonal-naive forecast repeats the final observed week without updating the forecast from newly observed test values. Both models therefore make fixed-horizon forecasts within each fold.


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.statespace.sarimax import SARIMAX
from sklearn.metrics import mean_absolute_error, mean_squared_error

# --- Exercise 1: Generate sales data ---
np.random.seed(42)
n = 240
dates = pd.date_range(
    start="2026-01-01",
    periods=n,
    freq="D"
)
trend = np.linspace(1000, 1600, n)
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
seasonality = weekday_effects[dates.dayofweek]
noise = np.random.normal(0, 50, n)
sales = trend + seasonality + noise

df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
}).set_index("Date")

df["Sales"].plot(figsize=(14, 5), title="Daily Retail Sales")
plt.tight_layout()
plt.show()

# --- Exercise 2: Create expanding-window splits ---
initial_train_size = 120
test_size = 14
n_splits = 4

print("--- Expanding Window Splits ---")
for fold in range(n_splits):
    train_end = initial_train_size + fold * test_size
    test_end = train_end + test_size
    train = df.iloc[:train_end]
    test = df.iloc[train_end:test_end]
    print(f"\nFold {fold + 1}")
    print("Training size:", len(train))
    print("Testing size:", len(test))
    print("Training ends:", train.index[-1].date())
    print("Testing starts:", test.index[0].date())
    print("Testing ends:", test.index[-1].date())

# --- Exercise 3: Evaluate SARIMA across folds ---
fold_results = []

for fold in range(n_splits):
    train_end = initial_train_size + fold * test_size
    test_end = train_end + test_size
    train = df["Sales"].iloc[:train_end]
    test = df["Sales"].iloc[train_end:test_end]
    
    model = SARIMAX(
        train,
        order=(1, 1, 1),
        seasonal_order=(1, 1, 1, 7),
        enforce_stationarity=False,
        enforce_invertibility=False
    )
    model_fit = model.fit(disp=False)
    forecast = model_fit.get_forecast(
        steps=len(test)
    ).predicted_mean
    
    mae = mean_absolute_error(test, forecast)
    rmse = np.sqrt(mean_squared_error(test, forecast))
    
    fold_results.append({
        "Fold": fold + 1,
        "Train_Size": len(train),
        "MAE": mae,
        "RMSE": rmse
    })

fold_df = pd.DataFrame(fold_results)
print("\n--- SARIMA Fold Results ---")
print(fold_df)

# --- Exercise 4: Compare against seasonal naive ---
naive_results = []
for fold in range(n_splits):
    train_end = initial_train_size + fold * test_size
    test_end = train_end + test_size
    train = df["Sales"].iloc[:train_end]
    test = df["Sales"].iloc[train_end:test_end]
    
    last_week = train.iloc[-7:].to_numpy()
    forecast = np.tile(last_week, 2)[:len(test)]
    
    naive_results.append({
        "Fold": fold + 1,
        "MAE": mean_absolute_error(test, forecast),
        "RMSE": np.sqrt(mean_squared_error(test, forecast))
    })

naive_df = pd.DataFrame(naive_results)

comparison = pd.DataFrame({
    "Model": ["SARIMA", "Seasonal Naive"],
    "Average_MAE": [
        fold_df["MAE"].mean(),
        naive_df["MAE"].mean()
    ],
    "Average_RMSE": [
        fold_df["RMSE"].mean(),
        naive_df["RMSE"].mean()
    ]
})

print("\n--- Model Comparison ---")
print(comparison.round(2))
