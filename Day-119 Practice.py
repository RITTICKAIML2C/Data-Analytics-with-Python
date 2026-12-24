# Exercise 1: Generate a Seasonal Retail Dataset
# We'll create 120 days of retail sales with:
# - An upward trend.
# - Weekly seasonality.
# - Random noise.
# - Six deliberately inserted anomalies.
# Run the following code:
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)n = 120dates = pd.date_range(    start="2026-01-01",    periods=n,    freq="D")trend = np.linspace(1000, 1400, n)# Monday through Sunday.weekday_effects = np.array([    -100, -80, -50, 0, 50, 250, 200])weekday_index = dates.dayofweekweekly_effect = weekday_effects[weekday_index]noise = np.random.normal(0, 60, n)sales = trend + weekly_effect + noise# Insert six anomalies.anomaly_positions = [20, 35, 50, 65, 80, 100]anomaly_values = [2500, 100, 2800, 150, 3000, 50]for position, value in zip(    anomaly_positions,


# Your tasks
# 1. Confirm that the dataset contains 120 observations.
# 2. Identify the six inserted anomalies.
# 3. Explain how the weekday pattern affects sales.
# 4. Describe why a single global average may not represent normal sales accurately.
# Exercise 2: Build the Seven-Day Rolling Detector
# Use the approach from Day 118.
# df["Rolling_Mean"] = (    df["Sales"]    .shift(1)    .rolling(7)    .mean())df["Rolling_Std"] = (    df["Sales"]    .shift(1)    .rolling(7)    .std()    .replace(0, np.nan))df["Rolling_Z_Score"] = (    (df["Sales"] - df["Rolling_Mean"])    / df["Rolling_Std"])df["Rolling_Anomaly"] = (    df["Rolling_Z_Score"].abs() > 3)print(    df.loc[        df["Rolling_Anomaly"],        ["Date", "Sales", "Rolling_Z_Score"]    ])print(    "\nRolling anomalies detected:",    df["Rolling_Anomaly"].sum())


# Questions
# 1. How many anomalies were detected?
# 2. Were all six inserted anomalies detected?
# 3. Did the model flag any other dates?
# 4. Could weekly seasonality have affected the results?
# Exercise 3: Build a Weekday-Aware Detector
# Now calculate the historical baseline using the four previous occurrences of each weekday.
# df = df.sort_values("Date").copy()df["Weekday"] = df["Date"].dt.day_name()df["Weekday_Mean"] = (    df.groupby("Weekday")["Sales"]    .transform(        lambda s: s.shift(1).rolling(4, min_periods=4).mean()    ))df["Weekday_Std"] = (    df.groupby("Weekday")["Sales"]    .transform(        lambda s: s.shift(1).rolling(4, min_periods=4).std()    ))df["Weekday_Std"] = df["Weekday_Std"].replace(0, np.nan)df["Weekday_Z_Score"] = (    (df["Sales"] - df["Weekday_Mean"])    / df["Weekday_Std"])df["Weekday_Anomaly"] = (    df["Weekday_Z_Score"].abs() > 3)print(    df.loc[        df["Weekday_Anomaly"],        ["Date", "Weekday", "Sales", "Weekday_Z_Score"]    ])


# Questions
# 1. How many anomalies did the weekday-aware detector find?
# 2. Did it detect the six inserted anomalies?
# 3. How do its results differ from the rolling Z-score method?
# 4. Why might comparing the same weekday improve detection?
# 5. Why might the weekday-aware detector still miss an anomaly?
# Important: Don't assume the weekday-aware detector must perform better on every observation. Its baseline uses only four historical observations, so its estimates can be noisy.
# Exercise 4: Compare Both Detectors
# Let's build a comparison table.
# comparison = pd.DataFrame({    "Date": df["Date"],    "Sales": df["Sales"],    "Rolling_Anomaly": df["Rolling_Anomaly"],    "Weekday_Anomaly": df["Weekday_Anomaly"]})comparison["Both_Flagged"] = (    comparison["Rolling_Anomaly"]    & comparison["Weekday_Anomaly"])comparison["Either_Flagged"] = (    comparison["Rolling_Anomaly"]    | comparison["Weekday_Anomaly"])print(comparison.head(15))print("\nRolling detector flags:",      comparison["Rolling_Anomaly"].sum())print("Weekday detector flags:",      comparison["Weekday_Anomaly"].sum())print("Flagged by both:",      comparison["Both_Flagged"].sum())print("Flagged by either:",      comparison["Either_Flagged"].sum())


# Interpret the results
# Compare the two methods in terms of:
# - Number of detected anomalies.
# - Dates flagged by both methods.
# - Dates flagged by only one method.
# - Their suitability for retail monitoring.
# Remember that agreement does not automatically mean accuracy. We know which six observations we deliberately changed, but in a real business, the true anomaly labels may not be available.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# Exercise 1: Generate a Seasonal Retail Dataset
# ==========================================
np.random.seed(42)
n = 120
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")
trend = np.linspace(1000, 1400, n)

# Monday through Sunday effects
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
weekday_index = dates.dayofweek
weekly_effect = weekday_effects[weekday_index]
noise = np.random.normal(0, 60, n)
sales = trend + weekly_effect + noise

# Create DataFrame
df = pd.DataFrame({"Date": dates, "Sales": sales})

# Insert six anomalies
anomaly_positions = [20, 35, 50, 65, 80, 100]
anomaly_values = [2500, 100, 2800, 150, 3000, 50]

for position, value in zip(anomaly_positions, anomaly_values):
    df.loc[position, "Sales"] = value

print(f"Dataset generated. Total observations: {len(df)}\n")


# ==========================================
# Exercise 2: Build the Seven-Day Rolling Detector
# ==========================================
df["Rolling_Mean"] = (
    df["Sales"]
    .shift(1)
    .rolling(7)
    .mean()
)
df["Rolling_Std"] = (
    df["Sales"]
    .shift(1)
    .rolling(7)
    .std()
    .replace(0, np.nan)
)
df["Rolling_Z_Score"] = (
    (df["Sales"] - df["Rolling_Mean"]) 
    / df["Rolling_Std"]
)
df["Rolling_Anomaly"] = (
    df["Rolling_Z_Score"].abs() > 3
)

print("--- 7-Day Rolling Detector Results ---")
print(
    df.loc[
        df["Rolling_Anomaly"],
        ["Date", "Sales", "Rolling_Z_Score"]
    ]
)
print("\nRolling anomalies detected:", df["Rolling_Anomaly"].sum())
print("=" * 50)


# ==========================================
# Exercise 3: Build a Weekday-Aware Detector
# ==========================================
df = df.sort_values("Date").copy()
df["Weekday"] = df["Date"].dt.day_name()

df["Weekday_Mean"] = (
    df.groupby("Weekday")["Sales"]
    .transform(
        lambda s: s.shift(1).rolling(4, min_periods=4).mean()
    )
)
df["Weekday_Std"] = (
    df.groupby("Weekday")["Sales"]
    .transform(
        lambda s: s.shift(1).rolling(4, min_periods=4).std()
    )
)
df["Weekday_Std"] = df["Weekday_Std"].replace(0, np.nan)

df["Weekday_Z_Score"] = (
    (df["Sales"] - df["Weekday_Mean"]) 
    / df["Weekday_Std"]
)
df["Weekday_Anomaly"] = (
    df["Weekday_Z_Score"].abs() > 3
)

print("\n--- Weekday-Aware Detector Results ---")
print(
    df.loc[
        df["Weekday_Anomaly"],
        ["Date", "Weekday", "Sales", "Weekday_Z_Score"]
    ]
)
print("\nWeekday anomalies detected:", df["Weekday_Anomaly"].sum())
print("=" * 50)


# ==========================================
# Exercise 4: Compare Both Detectors
# ==========================================
comparison = pd.DataFrame({
    "Date": df["Date"],
    "Sales": df["Sales"],
    "Rolling_Anomaly": df["Rolling_Anomaly"],
    "Weekday_Anomaly": df["Weekday_Anomaly"]
})

comparison["Both_Flagged"] = (
    comparison["Rolling_Anomaly"] 
    & comparison["Weekday_Anomaly"]
)
comparison["Either_Flagged"] = (
    comparison["Rolling_Anomaly"] 
    | comparison["Weekday_Anomaly"]
)

print("\n--- Comparison Head (First 15 Rows) ---")
print(comparison.head(15))

print("\n--- Summary Metrics ---")
print("Rolling detector flags:", comparison["Rolling_Anomaly"].sum())
print("Weekday detector flags:", comparison["Weekday_Anomaly"].sum())
print("Flagged by both:       ", comparison["Both_Flagged"].sum())
print("Flagged by either:     ", comparison["Either_Flagged"].sum())
