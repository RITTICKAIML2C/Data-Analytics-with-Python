# Exercise 1: Generate a realistic retail sales dataset
# We'll create 180 days of sales containing:
# - An upward trend.
# - A weekly sales pattern.
# - Random noise.
# - Six deliberately inserted anomalies.
# Your task: Generate the dataset, inspect it, and visualize the sales pattern.
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)# Generate 180 days of datan = 180dates = pd.date_range(    start="2026-01-01",    periods=n,    freq="D")# Long-term upward trendtrend = np.linspace(1000, 1600, n)# Weekly seasonal effect: Monday through Sundayweekday_effects = np.array([    -100, -80, -50, 0, 50, 250, 200])weekly_seasonality = weekday_effects[dates.dayofweek]# Random variationnoise = np.random.normal(0, 50, n)# Combine the componentssales = trend + weekly_seasonality + noisedf = pd.DataFrame({    "Date": dates,    "Sales": sales})


# Questions
# 1. How many observations are in the dataset?
# 2. What is the overall direction of the sales trend?
# 3. Which days of the week generally have higher sales?
# 4. Why might a basic anomaly detector struggle with this dataset?
# Exercise 2: Decompose the time series
# First, install the required library if it isn't already available:
# pip install statsmodels

# Now perform additive decomposition using a seven-day seasonal period.
# from statsmodels.tsa.seasonal import seasonal_decompose# Set Date as the indexsales_series = df.set_index("Date")["Sales"]# Additive decompositiondecomposition = seasonal_decompose(    sales_series,    model="additive",    period=7,    extrapolate_trend="freq")# Extract componentsdf["Trend"] = decomposition.trend.valuesdf["Seasonal"] = decomposition.seasonal.valuesdf["Residual"] = decomposition.resid.values# Plot the componentsfig = decomposition.plot()fig.set_size_inches(14, 9)plt.tight_layout()plt.show()print(df[[    "Date",    "Sales",    "Trend",    "Seasonal",    "Residual"]].head(15))


# What do the outputs mean?
# - Trend: The estimated underlying sales direction.
# - Seasonal: The estimated repeating seven-day pattern.
# - Residual: The portion of sales not explained by the estimated trend and seasonality.
# For each observation, the components approximately satisfy:
# \[
# \text{Sales} = \text{Trend} + \text{Seasonal} + \text{Residual}
# \]
# Small numerical differences can occur because of floating-point precision.
# Questions
# 1. Does the trend generally increase over time?
# 2. Which weekdays have positive seasonal effects?
# 3. What does a large negative residual mean?
# 4. Why could the planted anomalies affect the estimated trend or seasonal component?
# 5. Why does choosing period=7 make sense for this dataset?
# Exercise 3: Detect anomalies using residual Z-scores
# Now we'll detect unusually large residuals.

# A standard Z-score is:
# \[
# Z_t = \frac{R_t-\mu_R}{\sigma_R}
# \]
# Where:
# - \(R_t\) is the residual.
# - \(\mu_R\) is the mean residual.
# - \(\sigma_R\) is the residual standard deviation.
# We'll flag observations with an absolute Z-score greater than 3.
# # Calculate residual Z-scoresresidual_mean = df["Residual"].mean()residual_std = df["Residual"].std()df["Residual_Z_Score"] = (    (df["Residual"] - residual_mean) / residual_std)# Flag anomaliesdf["Residual_Anomaly"] = (    df["Residual_Z_Score"].abs() > 3)# Display flagged observationsdetected = df[df["Residual_Anomaly"]]print("Total detected anomalies:", len(detected))print(    detected[[        "Date",        "Sales",        "Trend",        "Seasonal",        "Residual",        "Residual_Z_Score",        "Known_Anomaly"    ]])


# Evaluate the detector
# Because we deliberately planted six anomalies, we can compare the detector's predictions with the known labels.
# from sklearn.metrics import confusion_matrix, classification_reporty_true = df["Known_Anomaly"]y_pred = df["Residual_Anomaly"]print("Confusion Matrix:")print(confusion_matrix(y_true, y_pred, labels=[False, True]))print("\nClassification Report:")print(    classification_report(        y_true,        y_pred,        labels=[False, True],        target_names=["Normal", "Anomaly"],        zero_division=0    ))


# The confusion matrix uses this order:
# 	Predicted normal	Predicted anomaly
# Actually normal	True negatives	False positives
# Actually anomalous	False negatives	True positives


# Remember: We know which observations were planted anomalies because we generated the data ourselves. In real business data, the true labels are often unknown.
# Questions
# 1. How many of the six planted anomalies were detected?
# 2. Did the detector flag any normal observations?
# 3. What is the difference between precision and recall?
# 4. Which is more costly in your chosen business scenario: a false alarm or a missed anomaly?
# 5. Why might the global residual Z-score still fail to detect some anomalies?
# Exercise 4: Visualize the detected anomalies
# Create a chart showing the original sales data and the observations flagged by the residual detector.
# plt.figure(figsize=(14, 6))plt.plot(    df["Date"],    df["Sales"],    label="Sales",    alpha=0.8)plt.scatter(    df.loc[df["Residual_Anomaly"], "Date"],    df.loc[df["Residual_Anomaly"], "Sales"],    label="Detected Anomalies",    marker="x",    s=100)plt.scatter(    df.loc[df["Known_Anomaly"], "Date"],    df.loc[df["Known_Anomaly"], "Sales"],    label="Known Planted Anomalies",    marker="o",    facecolors="none",    s=120)plt.title("Residual-Based Anomaly Detection")plt.xlabel("Date")plt.ylabel("Sales")plt.legend()plt.xticks(rotation=45)plt.tight_layout()plt.show()
# This plot distinguishes the detector's alerts from the anomalies inserted into the dataset.
# An observation can be a true planted anomaly without being detected, and a detected anomaly can be a false positive.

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
