# Project: Retail Sales Anomaly Monitoring System
# Business scenario:

# You're a data analyst at an online retail company. Management wants a simple system that flags unusual daily sales so the operations team can investigate potential problems or unexpected opportunities.

# Your job is to build an initial monitoring report.
# Task 1: Create a complete anomaly table
# Your final DataFrame should contain:
# Column	Description
# Date	Date of the observation
# Sales	Actual sales
# Rolling_Mean	Historical rolling average
# Rolling_Std	Historical rolling standard deviation
# Rolling_Z_Score	Deviation relative to the historical baseline
# Anomaly	Whether the observation was flagged


# Display only the observations flagged as anomalies.
# Task 2: Add severity labels
# Create a Severity column using these rules:
# - Normal: absolute rolling Z-score is at most 2.
# - Moderate: absolute rolling Z-score is greater than 2 and at most 3.
# - High: absolute rolling Z-score is greater than 3.
# Example:
# conditions = [    df["Rolling_Z_Score"].abs() <= 2,    (        (df["Rolling_Z_Score"].abs() > 2)        & (df["Rolling_Z_Score"].abs() <= 3)    ),    df["Rolling_Z_Score"].abs() > 3]choices = ["Normal", "Moderate", "High"]df["Severity"] = np.select(    conditions,    choices,    default="Insufficient History")print(df[["Date", "Sales", "Rolling_Z_Score", "Severity"]].tail(15))


# The first seven observations do not have a valid rolling Z-score. We label these as Insufficient History rather than incorrectly classifying them as normal.
# Task 3: Summarize the results
# Calculate:
# - Total number of observations
# - Number of detected anomalies
# - Number of high-severity anomalies
# - Highest sales value
# - Lowest sales value
# - Average sales
# - Dates on which anomalies were detected
# Task 4: Answer the business questions
# Write your answers in your own words.
# 1. Why is a rolling baseline often more useful than a global mean for time-series anomaly detection?
# 2. Why should an anomaly not automatically be considered fraud or an error?
# 3. What is one advantage and one limitation of a seven-day rolling window?
# 4. How could weekly seasonality affect anomaly detection in retail sales?
# 5. What additional information would you examine before investigating an anomaly?
# 6. If sales increase steadily over several months, why might a rolling detector still produce false alarms?
# 7. How would you improve this system before deploying it in a real business?
# Advanced challenge: Since our dataset has weekly seasonality, investigate whether comparing each day with the same weekday in previous weeks would provide a more appropriate baseline than a simple rolling average. For example, compare a Monday with previous Mondays instead of treating every day as interchangeable.

import numpy as np
import pandas as pd

# 1. Setup Dataset
np.random.seed(42)
dates = pd.date_range(start="2026-01-01", periods=90, freq="D")
trend = np.linspace(1000, 1300, 90)
weekly_seasonality = np.array([100, 150, 120, 180, 250, 400, 350] * 13)[:90]
noise = np.random.normal(0, 70, 90)
sales = trend + weekly_seasonality + noise

sales[20] = 2500
sales[35] = 100
sales[50] = 2800
sales[65] = 150
sales[80] = 3000

df = pd.DataFrame({"Date": dates, "Sales": sales})

# 2. Rolling Baseline & Z-Score
window = 7
df["Rolling_Mean"] = df["Sales"].shift(1).rolling(window=window).mean()
df["Rolling_Std"] = df["Sales"].shift(1).rolling(window=window).std().replace(0, np.nan)
df["Rolling_Z_Score"] = (df["Sales"] - df["Rolling_Mean"]) / df["Rolling_Std"]
df["Anomaly"] = df["Rolling_Z_Score"].abs() > 3

# Task 1 & 2: Severity Labels & Complete Anomaly Table
conditions = [
    df["Rolling_Z_Score"].abs() <= 2,
    (df["Rolling_Z_Score"].abs() > 2) & (df["Rolling_Z_Score"].abs() <= 3),
    df["Rolling_Z_Score"].abs() > 3
]
choices = ["Normal", "Moderate", "High"]
df["Severity"] = np.select(conditions, choices, default="Insufficient History")

print("--- Task 1: Detected Anomalies Table ---")
anomalies_df = df[df["Anomaly"]]
print(anomalies_df[["Date", "Sales", "Rolling_Mean", "Rolling_Std", "Rolling_Z_Score", "Anomaly", "Severity"]])

# Task 3: Summary Statistics
print("\n--- Task 3: Summary Results ---")
print(f"Total observations: {len(df)}")
print(f"Number of detected anomalies: {df['Anomaly'].sum()}")
print(f"Number of high-severity anomalies: {(df['Severity'] == 'High').sum()}")
print(f"Highest sales value: {df['Sales'].max():.2f}")
print(f"Lowest sales value: {df['Sales'].min():.2f}")
print(f"Average sales: {df['Sales'].mean():.2f}")
print("Anomaly dates:", df.loc[df["Anomaly"], "Date"].dt.strftime("%Y-%m-%d").tolist())
