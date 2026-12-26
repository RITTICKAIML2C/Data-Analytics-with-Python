# Part 3 — Mini Project 🏆
# Project: Retail Sales Anomaly Monitoring System
# Business scenario: You are a data analyst at a retail company. Management wants to identify unexpected changes in daily sales while accounting for the company's growth and weekly sales patterns.

# Build a small monitoring system that:
# 1. Decomposes daily sales into trend, seasonality, and residuals.
# 2. Detects anomalies using residual Z-scores.
# 3. Compares predictions against the planted anomaly labels.
# 4. Assigns a review priority.
# 5. Produces a business-friendly monitoring report.
# Step 1: Create a monitoring report
# Use your existing df DataFrame.
# monitoring_df = df[[    "Date",    "Sales",    "Trend",    "Seasonal",    "Residual",    "Residual_Z_Score",    "Residual_Anomaly",    "Known_Anomaly"]].copy()monitoring_df["Priority"] = np.select(    [        monitoring_df["Residual_Anomaly"]        & (monitoring_df["Residual_Z_Score"].abs() > 4),        monitoring_df["Residual_Anomaly"]    ],    [        "High Priority",        "Review"    ],    default="Normal")print(monitoring_df.tail(15))


# Here, a detected observation with an absolute Z-score greater than 4 receives higher priority. This is a simple demonstration rule, not a universally appropriate business threshold.
# Step 2: Calculate performance metrics
# true_positive = (    monitoring_df["Residual_Anomaly"]    & monitoring_df["Known_Anomaly"]).sum()false_positive = (    monitoring_df["Residual_Anomaly"]    & ~monitoring_df["Known_Anomaly"]).sum()false_negative = (    ~monitoring_df["Residual_Anomaly"]    & monitoring_df["Known_Anomaly"]).sum()true_negative = (    ~monitoring_df["Residual_Anomaly"]    & ~monitoring_df["Known_Anomaly"]).sum()precision = (    true_positive / (true_positive + false_positive)    if true_positive + false_positive > 0    else 0)recall = (    true_positive / (true_positive + false_negative)    if true_positive + false_negative > 0    else 0)print("True positives:", true_positive)print("False positives:", false_positive)print("False negatives:", false_negative)print("True negatives:", true_negative)


# Step 3: Build a business summary
# summary = {    "Total Days": len(monitoring_df),    "Known Anomalies": int(monitoring_df["Known_Anomaly"].sum()),    "Detected Anomalies": int(monitoring_df["Residual_Anomaly"].sum()),    "High Priority Alerts": int(        (monitoring_df["Priority"] == "High Priority").sum()    ),    "Review Alerts": int(        (monitoring_df["Priority"] == "Review").sum()    ),    "True Positives": int(true_positive),    "False Positives": int(false_positive),    "False Negatives": int(false_negative),    "Precision": round(precision, 3),    "Recall": round(recall, 3)}summary_df = pd.DataFrame(    list(summary.items()),    columns=["Metric", "Value"])print(summary_df)


# Step 4: Answer the business questions
# Imagine you are presenting your results to a sales manager.
# 1. Business interpretation: What might a large negative sales residual indicate?
# 2. False positives: Why might a normal sales day receive an anomaly alert?
# 3. Threshold selection: What are the trade-offs between using Z-score thresholds of 2, 3, and 4?
# 4. Model limitations: Why might classical decomposition be unsuitable for a live, real-time monitoring system without further changes?
# 5. Business response: What should the company investigate after an unusually large negative residual?
# 6. Model improvement: How could you make the system more robust to extreme values when estimating residual variability?
# 7. Evaluation: Why should you evaluate both precision and recall rather than only the number of detected anomalies?
# Part 4 — Advanced Challenge 🔥
# Try to complete this section after the main exercises.
# Challenge A: Compare with a rolling Z-score
# Use the rolling detector from Day 119.
# df["Rolling_Mean"] = (    df["Sales"].shift(1).rolling(7).mean())df["Rolling_Std"] = (    df["Sales"].shift(1).rolling(7).std())df["Rolling_Z_Score"] = (    (df["Sales"] - df["Rolling_Mean"])    / df["Rolling_Std"].replace(0, np.nan))df["Rolling_Anomaly"] = (    df["Rolling_Z_Score"].abs() > 3)print(    "Residual-based alerts:",    int(df["Residual_Anomaly"].sum()))print(    "Rolling Z-score alerts:",    int(df["Rolling_Anomaly"].sum()))print(    "Known planted anomalies:",    int(df["Known_Anomaly"].sum()))


# Compare both methods against the known anomaly labels.

# Important: Classical decomposition estimates trend and seasonality using the time series as a whole. Because it can use future observations to estimate components, its results can benefit from information that would not have been available at the time an alert was supposed to be generated. This is called look-ahead bias in an operational setting.

# For production monitoring, consider a rolling or expanding historical training window, a forecasting model with prediction intervals, or another method that only uses information available at the time of detection.
# Challenge B: Investigate a robust residual threshold
# The mean and standard deviation can be influenced by extreme residuals. Try using the median and median absolute deviation (MAD).

# For residuals \(R\):
# \[
# MAD = \operatorname{median}(|R-\operatorname{median}(R)|)
# \]
# A robust modified Z-score is:
# \[
# M_t =
# \frac{0.6745(R_t-\operatorname{median}(R))}{MAD}
# \]
# residual_median = df["Residual"].median()mad = np.median(    np.abs(df["Residual"] - residual_median))if mad > 0:    df["Modified_Residual_Z"] = (        0.6745        * (df["Residual"] - residual_median)        / mad    )    df["Robust_Residual_Anomaly"] = (        df["Modified_Residual_Z"].abs() > 3.5    )else:    df["Modified_Residual_Z"] = np.nan    df["Robust_Residual_Anomaly"] = Falseprint(    "Robust residual alerts:",    int(df["Robust_Residual_Anomaly"].sum()))


# Compare its precision and recall with those of the ordinary residual Z-score.

# One caution: Robust statistics help reduce sensitivity to extreme values, but they cannot correct a poorly estimated trend, an incorrect seasonal period, or a residual distribution that changes over time.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from statsmodels.tsa.seasonal import seasonal_decompose

# Set random seed for reproducibility
np.random.seed(42)

# --- 1. DATA GENERATION & PLANTING ANOMALIES ---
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

# Create base DataFrame
df = pd.DataFrame({
    "Date": dates,
    "Sales": sales,
    "Known_Anomaly": known_anomaly_mask
})


# --- 2. TIME SERIES DECOMPOSITION ---
sales_series = df.set_index("Date")["Sales"]

decomposition = seasonal_decompose(
    sales_series,
    model="additive",
    period=7,
    extrapolate_trend="freq"
)

df["Trend"] = decomposition.trend.values
df["Seasonal"] = decomposition.seasonal.values
df["Residual"] = decomposition.resid.values


# --- 3. STANDARD RESIDUAL Z-SCORES & MONITORING SYSTEM ---
residual_mean = df["Residual"].mean()
residual_std = df["Residual"].std()

df["Residual_Z_Score"] = (df["Residual"] - residual_mean) / residual_std
df["Residual_Anomaly"] = df["Residual_Z_Score"].abs() > 3

# Step 1: Create monitoring report & priority assignment
monitoring_df = df[[
    "Date", "Sales", "Trend", "Seasonal", 
    "Residual", "Residual_Z_Score", "Residual_Anomaly", "Known_Anomaly"
]].copy()

monitoring_df["Priority"] = np.select(
    [
        monitoring_df["Residual_Anomaly"] & (monitoring_df["Residual_Z_Score"].abs() > 4),
        monitoring_df["Residual_Anomaly"]
    ],
    [
        "High Priority",
        "Review"
    ],
    default="Normal"
)

print("--- Monitoring Report (Last 15 Days) ---")
print(monitoring_df.tail(15))

# Step 2: Calculate performance metrics
true_positive = (monitoring_df["Residual_Anomaly"] & monitoring_df["Known_Anomaly"]).sum()
false_positive = (monitoring_df["Residual_Anomaly"] & ~monitoring_df["Known_Anomaly"]).sum()
false_negative = (~monitoring_df["Residual_Anomaly"] & monitoring_df["Known_Anomaly"]).sum()
true_negative = (~monitoring_df["Residual_Anomaly"] & ~monitoring_df["Known_Anomaly"]).sum()

precision = (true_positive / (true_positive + false_positive) if true_positive + false_positive > 0 else 0)
recall = (true_positive / (true_positive + false_negative) if true_positive + false_negative > 0 else 0)

# Step 3: Build business summary
summary = {
    "Total Days": len(monitoring_df),
    "Known Anomalies": int(monitoring_df["Known_Anomaly"].sum()),
    "Detected Anomalies": int(monitoring_df["Residual_Anomaly"].sum()),
    "High Priority Alerts": int((monitoring_df["Priority"] == "High Priority").sum()),
    "Review Alerts": int((monitoring_df["Priority"] == "Review").sum()),
    "True Positives": int(true_positive),
    "False Positives": int(false_positive),
    "False Negatives": int(false_negative),
    "Precision": round(precision, 3),
    "Recall": round(recall, 3)
}

summary_df = pd.DataFrame(list(summary.items()), columns=["Metric", "Value"])
print("\n--- Business Summary Report ---")
print(summary_df)


# --- 4. PART 4: ADVANCED CHALLENGES ---

print("\n" + "="*40)
print("PART 4: ADVANCED CHALLENGES")
print("="*40)

# Challenge A: Compare with a Rolling Z-Score
df["Rolling_Mean"] = df["Sales"].shift(1).rolling(7).mean()
df["Rolling_Std"] = df["Sales"].shift(1).rolling(7).std()
df["Rolling_Z_Score"] = (df["Sales"] - df["Rolling_Mean"]) / df["Rolling_Std"].replace(0, np.nan)
df["Rolling_Anomaly"] = df["Rolling_Z_Score"].abs() > 3

print("\n[Challenge A: Rolling Z-Score Comparison]")
print("Residual-based alerts:", int(df["Residual_Anomaly"].sum()))
print("Rolling Z-score alerts:", int(df["Rolling_Anomaly"].sum()))
print("Known planted anomalies:", int(df["Known_Anomaly"].sum()))

# Rolling performance metrics evaluation
rolling_tp = (df["Rolling_Anomaly"] & df["Known_Anomaly"]).sum()
rolling_fp = (df["Rolling_Anomaly"] & ~df["Known_Anomaly"]).sum()
rolling_fn = (~df["Rolling_Anomaly"] & df["Known_Anomaly"]).sum()
rolling_precision = (rolling_tp / (rolling_tp + rolling_fp) if rolling_tp + rolling_fp > 0 else 0)
rolling_recall = (rolling_tp / (rolling_tp + rolling_fn) if rolling_tp + rolling_fn > 0 else 0)
print(f"Rolling Z-Score Precision: {rolling_precision:.3f} | Recall: {rolling_recall:.3f}")


# Challenge B: Investigate a Robust Residual Threshold (MAD / Modified Z-Score)
residual_median = df["Residual"].median()
mad = np.median(np.abs(df["Residual"] - residual_median))

if mad > 0:
    df["Modified_Residual_Z"] = 0.6745 * (df["Residual"] - residual_median) / mad
    df["Robust_Residual_Anomaly"] = df["Modified_Residual_Z"].abs() > 3.5
else:
    df["Modified_Residual_Z"] = np.nan
    df["Robust_Residual_Anomaly"] = False

print("\n[Challenge B: Robust Residual Threshold]")
print("Robust residual alerts:", int(df["Robust_Residual_Anomaly"].sum()))

# Robust performance metrics evaluation
robust_tp = (df["Robust_Residual_Anomaly"] & df["Known_Anomaly"]).sum()
robust_fp = (df["Robust_Residual_Anomaly"] & ~df["Known_Anomaly"]).sum()
robust_fn = (~df["Robust_Residual_Anomaly"] & df["Known_Anomaly"]).sum()
robust_precision = (robust_tp / (robust_tp + robust_fp) if robust_tp + robust_fp > 0 else 0)
robust_recall = (robust_tp / (robust_tp + robust_fn) if robust_tp + robust_fn > 0 else 0)
print(f"Robust Residual Precision: {robust_precision:.3f} | Recall: {robust_recall:.3f}")
