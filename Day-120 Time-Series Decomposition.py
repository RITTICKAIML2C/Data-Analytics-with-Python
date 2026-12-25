# # 1. What is time-series decomposition?
# A time series can be decomposed using either an additive or multiplicative model.

# # 2. Why analyze residuals?
# The raw sales value alone doesn't tell the full story. Residuals help us assess how far actual sales deviate from the estimated trend and seasonal pattern.

# # 3. How does decomposition-based anomaly detection work?
# The process is:
# 1. Collect time-series data.
# 2. Estimate the trend.
# 3. Estimate the seasonal pattern.
# 4. Calculate residuals.
# 5. Measure how unusual each residual is.
# 6. Flag observations that exceed a threshold.
# 7. Investigate the flagged observations.

# # 4. Why not just use a rolling Z-score?
# A rolling Z-score compares today's sales with recent observations. If sales have a trend or repeating weekly pattern, that comparison can sometimes produce misleading alerts.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose
from sklearn.metrics import confusion_matrix, classification_report

# Set random seed for reproducibility
np.random.seed(42)

# --- EXERCISE 1: Generate Dataset ---
n = 180
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")

# Long-term upward trend
trend = np.linspace(1000, 1600, n)

# Weekly seasonal effect: Monday through Sunday
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
weekly_seasonality = weekday_effects[dates.dayofweek]

# Random variation
noise = np.random.normal(0, 50, n)

# Combine baseline components
sales = trend + weekly_seasonality + noise

# Plant 6 deliberate anomalies (spikes and drops)
known_anomaly_indices = [25, 60, 95, 120, 150, 170]
anomaly_magnitudes = [350, -400, 300, -350, 450, -300]

known_anomaly_mask = np.zeros(n, dtype=bool)
for idx, mag in zip(known_anomaly_indices, anomaly_magnitudes):
    sales[idx] += mag
    known_anomaly_mask[idx] = True

# Create DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Sales": sales,
    "Known_Anomaly": known_anomaly_mask
})


# --- EXERCISE 2: Time Series Decomposition ---
sales_series = df.set_index("Date")["Sales"]

decomposition = seasonal_decompose(
    sales_series,
    model="additive",
    period=7,
    extrapolate_trend="freq"
)

# Extract components into the DataFrame
df["Trend"] = decomposition.trend.values
df["Seasonal"] = decomposition.seasonal.values
df["Residual"] = decomposition.resid.values

# Plot the decomposition components
fig = decomposition.plot()
fig.set_size_inches(14, 9)
plt.tight_layout()
plt.show()

print("--- First 15 rows with components ---")
print(df[["Date", "Sales", "Trend", "Seasonal", "Residual"]].head(15))


# --- EXERCISE 3: Detect Anomalies Using Residual Z-Scores ---
residual_mean = df["Residual"].mean()
residual_std = df["Residual"].std()

df["Residual_Z_Score"] = (df["Residual"] - residual_mean) / residual_std
df["Residual_Anomaly"] = df["Residual_Z_Score"].abs() > 3

detected = df[df["Residual_Anomaly"]]
print(f"\nTotal detected anomalies: {len(detected)}")
print(detected[["Date", "Sales", "Trend", "Seasonal", "Residual", "Residual_Z_Score", "Known_Anomaly"]])

# Evaluate Detector Performance
y_true = df["Known_Anomaly"]
y_pred = df["Residual_Anomaly"]

print("\nConfusion Matrix:")
print(confusion_matrix(y_true, y_pred, labels=[False, True]))

print("\nClassification Report:")
print(classification_report(
    y_true,
    y_pred,
    labels=[False, True],
    target_names=["Normal", "Anomaly"],
    zero_division=0
))


# --- EXERCISE 4: Visualize Detected Anomalies ---
plt.figure(figsize=(14, 6))
plt.plot(df["Date"], df["Sales"], label="Sales", alpha=0.8)

plt.scatter(
    df.loc[df["Residual_Anomaly"], "Date"],
    df.loc[df["Residual_Anomaly"], "Sales"],
    label="Detected Anomalies",
    marker="x",
    s=100,
    color="red"
)

plt.scatter(
    df.loc[df["Known_Anomaly"], "Date"],
    df.loc[df["Known_Anomaly"], "Sales"],
    label="Known Planted Anomalies",
    marker="o",
    facecolors="none",
    edgecolors="green",
    s=120,
    linewidth=2
)

plt.title("Residual-Based Anomaly Detection")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
