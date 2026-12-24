# Part 3 — Mini Project 🏢
# Project: Weekday-Aware Retail Sales Monitoring
# Business scenario:

# You're working for an online retail company. The operations team wants to identify days with unusually high or low sales without generating excessive alerts every weekend.

# You must compare a simple rolling detector with a weekday-aware detector and recommend an approach.
# Task 1: Build the final monitoring table
# Include the following columns:
# Column	Purpose
# Date	Transaction date
# Sales	Actual sales
# Weekday	Day of the week
# Rolling_Mean	Seven-day historical average
# Rolling_Z_Score	Rolling anomaly score
# Rolling_Anomaly	Rolling detector flag
# Weekday_Mean	Mean of the previous four occurrences of the weekday
# Weekday_Z_Score	Weekday-aware anomaly score
# Weekday_Anomaly	Weekday-aware detector flag


# Display the rows flagged by at least one detector.
# Task 2: Add a business priority label
# Use this rule:
# - High Priority: both detectors flag the observation.
# - Review: only one detector flags it.
# - Normal: neither detector flags it.
# - Insufficient History: neither detector can calculate a valid score.
# Be careful: the Insufficient History category should apply only when there is insufficient historical information for the detectors you are evaluating. You should not classify a row as normal merely because its anomaly score is missing.
# Task 3: Summarize the monitoring results
# Calculate:
# 1. Total observations.
# 2. Number of rolling anomalies.
# 3. Number of weekday-aware anomalies.
# 4. Number flagged by both detectors.
# 5. Number flagged by either detector.
# 6. Number of high-priority alerts.
# 7. Dates of the detected anomalies.
# Task 4: Answer the business questions
# Write your answers in your own words.

# Q1. Why might a weekday-aware baseline be more appropriate for retail sales than a global rolling average?

# Q2. What is one limitation of using only the previous four occurrences of a weekday?

# Q3. Why should a business investigate an anomaly rather than automatically classify it as fraud?

# Q4. If both detectors flag the same date, what does that tell you? What does it not tell you?

# Q5. How could a promotional campaign affect both detection methods?

# Q6. How would you handle a business with strong monthly or annual seasonality?

# Q7. Before deploying this system, how would you evaluate whether it generates too many false alarms or misses important events?
# Advanced challenge ⭐
# Try modifying the weekday-aware detector to use the median and median absolute deviation (MAD) instead of the mean and standard deviation.

# This can make the baseline more resistant to extreme historical observations.

# For a set of historical observations:
# \[
# MAD = \operatorname{median}(|X_i-\operatorname{median}(X)|)
# \]
# A modified Z-score can then be calculated as:
# \[
# MZ_t =
# \frac{0.6745(X_t-\operatorname{median}(X))}
# {MAD}
# \]
# Investigate what happens when MAD is zero, and explain why a production system needs to handle that situation explicitly.

import numpy as np
import pandas as pd

# ==========================================
# Setup: Generate Dataset & Base Detectors
# ==========================================
np.random.seed(42)
n = 120
dates = pd.date_range(start="2026-01-01", periods=n, freq="D")
trend = np.linspace(1000, 1400, n)
weekday_effects = np.array([-100, -80, -50, 0, 50, 250, 200])
weekday_index = dates.dayofweek
weekly_effect = weekday_effects[weekday_index]
noise = np.random.normal(0, 60, n)
sales = trend + weekly_effect + noise

df = pd.DataFrame({"Date": dates, "Sales": sales})

# Insert six anomalies
anomaly_positions = [20, 35, 50, 65, 80, 100]
anomaly_values = [2500, 100, 2800, 150, 3000, 50]
for pos, val in zip(anomaly_positions, anomaly_values):
    df.loc[pos, "Sales"] = val

# 1. 7-Day Rolling Detector
df["Rolling_Mean"] = df["Sales"].shift(1).rolling(7).mean()
df["Rolling_Std"] = df["Sales"].shift(1).rolling(7).std().replace(0, np.nan)
df["Rolling_Z_Score"] = (df["Sales"] - df["Rolling_Mean"]) / df["Rolling_Std"]
df["Rolling_Anomaly"] = df["Rolling_Z_Score"].abs() > 3

# 2. Weekday-Aware Detector
df = df.sort_values("Date").copy()
df["Weekday"] = df["Date"].dt.day_name()

df["Weekday_Mean"] = (
    df.groupby("Weekday")["Sales"]
    .transform(lambda s: s.shift(1).rolling(4, min_periods=4).mean())
)
df["Weekday_Std"] = (
    df.groupby("Weekday")["Sales"]
    .transform(lambda s: s.shift(1).rolling(4, min_periods=4).std())
)
df["Weekday_Std"] = df["Weekday_Std"].replace(0, np.nan)
df["Weekday_Z_Score"] = (df["Sales"] - df["Weekday_Mean"]) / df["Weekday_Std"]
df["Weekday_Anomaly"] = df["Weekday_Z_Score"].abs() > 3


# ==========================================
# Task 1 & 2: Final Monitoring Table & Priority Labelling
# ==========================================
final_df = pd.DataFrame({
    "Date": df["Date"],
    "Sales": df["Sales"],
    "Weekday": df["Weekday"],
    "Rolling_Mean": df["Rolling_Mean"],
    "Rolling_Z_Score": df["Rolling_Z_Score"],
    "Rolling_Anomaly": df["Rolling_Anomaly"],
    "Weekday_Mean": df["Weekday_Mean"],
    "Weekday_Z_Score": df["Weekday_Z_Score"],
    "Weekday_Anomaly": df["Weekday_Anomaly"]
})

def assign_priority(row):
    # Rule: Insufficient history applies when scores cannot be calculated
    if pd.isna(row["Rolling_Z_Score"]) or pd.isna(row["Weekday_Z_Score"]):
        return "Insufficient History"
    elif row["Rolling_Anomaly"] and row["Weekday_Anomaly"]:
        return "High Priority"
    elif row["Rolling_Anomaly"] or row["Weekday_Anomaly"]:
        return "Review"
    else:
        return "Normal"

final_df["Priority"] = final_df.apply(assign_priority, axis=1)

print("=== Task 1 & 2: Flagged Rows & Priorities ===")
flagged_rows = final_df[final_df["Rolling_Anomaly"] | final_df["Weekday_Anomaly"]]
print(flagged_rows[["Date", "Sales", "Rolling_Anomaly", "Weekday_Anomaly", "Priority"]].to_string())


# ==========================================
# Task 3: Summarize Monitoring Results
# ==========================================
print("\n=== Task 3: Summary Metrics ===")
print(f"1. Total observations: {len(final_df)}")
print(f"2. Rolling anomalies: {final_df['Rolling_Anomaly'].sum()}")
print(f"3. Weekday-aware anomalies: {final_df['Weekday_Anomaly'].sum()}")
print(f"4. Flagged by both: {(final_df['Rolling_Anomaly'] & final_df['Weekday_Anomaly']).sum()}")
print(f"5. Flagged by either: {(final_df['Rolling_Anomaly'] | final_df['Weekday_Anomaly']).sum()}")
print(f"6. High-priority alerts: {(final_df['Priority'] == 'High Priority').sum()}")
anomaly_dates = final_df.loc[final_df['Rolling_Anomaly'] | final_df['Weekday_Anomaly'], 'Date'].dt.strftime('%Y-%m-%d').tolist()
print(f"7. Dates of detected anomalies: {anomaly_dates}")


# ==========================================
# Advanced Challenge: Median & MAD Detector
# ==========================================
def rolling_mad(s, window=4):
    return s.shift(1).rolling(window, min_periods=window).apply(
        lambda x: np.median(np.abs(x - np.median(x))), raw=True
    )

def rolling_median(s, window=4):
    return s.shift(1).rolling(window, min_periods=window).median()

df["Weekday_Median"] = df.groupby("Weekday")["Sales"].transform(lambda s: rolling_median(s, 4))
df["Weekday_MAD"] = df.groupby("Weekday")["Sales"].transform(lambda s: rolling_mad(s, 4))
df["Weekday_MAD_Safe"] = df["Weekday_MAD"].replace(0, np.nan)

df["Modified_Z_Score"] = (
    0.6745 * (df["Sales"] - df["Weekday_Median"]) / df["Weekday_MAD_Safe"]
)
df["MAD_Anomaly"] = df["Modified_Z_Score"].abs() > 3.5

print("\n=== Advanced Challenge: MAD Anomalies Detected ===")
print(df.loc[df["MAD_Anomaly"], ["Date", "Weekday", "Sales", "Modified_Z_Score"]].to_string())


def assign_priority(row):
    rolling_score_missing = pd.isna(row["Rolling_Z_Score"])
    weekday_score_missing = pd.isna(row["Weekday_Z_Score"])

    if rolling_score_missing and weekday_score_missing:
        return "Insufficient History"
