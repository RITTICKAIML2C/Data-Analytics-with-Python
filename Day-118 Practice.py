# Create a Daily Sales Dataset
# We'll generate 90 days of sales with weekly seasonality and deliberately insert five anomalies.

# Run this code first:
# import numpy as npimport pandas as pdimport matplotlib.pyplot as pltnp.random.seed(42)dates = pd.date_range(    start="2026-01-01",    periods=90,    freq="D")trend = np.linspace(1000, 1300, 90)weekly_seasonality = np.array([    100, 150, 120, 180, 250, 400, 350] * 13)[:90]noise = np.random.normal(0, 70, 90)sales = trend + weekly_seasonality + noise# Introduce five unusual observations.sales[20] = 2500sales[35] = 100sales[50] = 2800sales[65] = 150sales[80] = 3000df = pd.DataFrame({    "Date": dates,    "Sales": sales})print(df.head())print("\nDataset shape:", df.shape)


# Your task
# 1. Run the code.
# 2. Check the dataset's shape.
# 3. Confirm that the dates are stored as datetime values.
# 4. Plot daily sales.
# Use:
# plt.figure(figsize=(14, 5))plt.plot(    df["Date"],    df["Sales"],    label="Daily Sales")plt.title("Daily Sales Over 90 Days")plt.xlabel("Date")plt.ylabel("Sales")plt.legend()plt.xticks(rotation=45)plt.tight_layout()plt.show()


# Question: Can you visually identify the five deliberately inserted anomalies?
# Exercise 2: Detect Anomalies with a Rolling Z-Score
# Create a seven-day historical baseline.
# window = 7df["Rolling_Mean"] = (    df["Sales"]    .shift(1)    .rolling(window=window)    .mean())df["Rolling_Std"] = (    df["Sales"]    .shift(1)    .rolling(window=window)    .std())# Avoid division by zero when historical variation is zero.df["Rolling_Std"] = df["Rolling_Std"].replace(0, np.nan)df["Rolling_Z_Score"] = (    (df["Sales"] - df["Rolling_Mean"])    / df["Rolling_Std"])df["Anomaly"] = df["Rolling_Z_Score"].abs() > 3anomalies = df[df["Anomaly"]]print("Number of detected anomalies:", len(anomalies))print(    anomalies[        ["Date", "Sales", "Rolling_Mean", "Rolling_Z_Score"]    ])


# Your task
# Answer these questions after running the code:
# 1. How many anomalies did the rolling Z-score detect?
# 2. Did it detect all five deliberately inserted anomalies?
# 3. Did it identify any additional observations?
# 4. Why might an inserted anomaly go undetected?
# 5. Why does the rolling baseline begin only after seven observations?
# Remember: The number of detected anomalies does not have to equal five. Our goal is to evaluate how well the method identifies unusual observations, not to force a particular result.
# Exercise 3: Experiment with Different Windows
# Now compare 7-day, 14-day, and 30-day rolling windows.
# results = []for window in [7, 14, 30]:    rolling_mean = (        df["Sales"]        .shift(1)        .rolling(window=window)        .mean()    )    rolling_std = (        df["Sales"]        .shift(1)        .rolling(window=window)        .std()        .replace(0, np.nan)    )    rolling_z = (        (df["Sales"] - rolling_mean)        / rolling_std    )    anomaly_mask = rolling_z.abs() > 3    results.append({        "Window": window,        "Detected_Anomalies": int(anomaly_mask.sum()),        "Flagged_Dates": df.loc[            anomaly_mask, "Date"        ].dt.strftime("%Y-%m-%d").tolist()    })results_df = pd.DataFrame(results)


# Your task
# Compare the results and explain:
# - Which window detected the most anomalies?
# - Which window would you choose for daily retail sales?
# - Why might a longer window produce different results?
# - What risks arise if the window is too short?
# There isn't necessarily one correct window. Your explanation should connect the choice to business needs and the data's behavior.
# Exercise 4: Visualize the Detected Anomalies
# Create a chart that shows the sales series and the points flagged by your seven-day detector.
# plt.figure(figsize=(14, 6))plt.plot(    df["Date"],    df["Sales"],    label="Daily Sales")plt.plot(    df["Date"],    df["Rolling_Mean"],    label="Previous 7-Day Mean")plt.scatter(    df.loc[df["Anomaly"], "Date"],    df.loc[df["Anomaly"], "Sales"],    label="Detected Anomalies",    marker="x",    s=100)plt.title("Daily Sales and Rolling Anomaly Detection")plt.xlabel("Date")plt.ylabel("Sales")plt.legend()plt.xticks(rotation=45)plt.tight_layout()plt.show()


# Business interpretation: The chart should help an analyst see whether flagged points represent sharp deviations from recent sales or potentially legitimate changes in the business.

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ==========================================
# EXERCISE 1: Create Dataset & Plot
# ==========================================
np.random.seed(42)
dates = pd.date_range(
    start="2026-01-01",
    periods=90,
    freq="D"
)
trend = np.linspace(1000, 1300, 90)
weekly_seasonality = np.array([
    100, 150, 120, 180, 250, 400, 350
] * 13)[:90]
noise = np.random.normal(0, 70, 90)
sales = trend + weekly_seasonality + noise

# Introduce five unusual observations.
sales[20] = 2500
sales[35] = 100
sales[50] = 2800
sales[65] = 150
sales[80] = 3000

df = pd.DataFrame({
    "Date": dates,
    "Sales": sales
})

print("--- Exercise 1 ---")
print(df.head())
print("\nDataset shape:", df.shape)
print("Are dates datetime values?", pd.api.types.is_datetime64_any_dtype(df["Date"]))

# Plot Daily Sales
plt.figure(figsize=(14, 5))
plt.plot(
    df["Date"],
    df["Sales"],
    label="Daily Sales"
)
plt.title("Daily Sales Over 90 Days")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ==========================================
# EXERCISE 2: Detect Anomalies with Rolling Z-Score (7-Day)
# ==========================================
window = 7
df["Rolling_Mean"] = (
    df["Sales"]
    .shift(1)
    .rolling(window=window)
    .mean()
)
df["Rolling_Std"] = (
    df["Sales"]
    .shift(1)
    .rolling(window=window)
    .std()
)
# Avoid division by zero when historical variation is zero.
df["Rolling_Std"] = df["Rolling_Std"].replace(0, np.nan)
df["Rolling_Z_Score"] = (
    (df["Sales"] - df["Rolling_Mean"])
    / df["Rolling_Std"]
)
df["Anomaly"] = df["Rolling_Z_Score"].abs() > 3
anomalies = df[df["Anomaly"]]

print("\n--- Exercise 2 Results ---")
print("Number of detected anomalies:", len(anomalies))
print(
    anomalies[
        ["Date", "Sales", "Rolling_Mean", "Rolling_Z_Score"]
    ]
)


# ==========================================
# EXERCISE 3: Experiment with Different Windows
# ==========================================
results = []
for w in [7, 14, 30]:
    rolling_mean = (
        df["Sales"]
        .shift(1)
        .rolling(window=w)
        .mean()
    )
    rolling_std = (
        df["Sales"]
        .shift(1)
        .rolling(window=w)
        .std()
        .replace(0, np.nan)
    )
    rolling_z = (
        (df["Sales"] - rolling_mean)
        / rolling_std
    )
    anomaly_mask = rolling_z.abs() > 3
    results.append({
        "Window": w,
        "Detected_Anomalies": int(anomaly_mask.sum()),
        "Flagged_Dates": df.loc[
            anomaly_mask, "Date"
        ].dt.strftime("%Y-%m-%d").tolist()
    })

results_df = pd.DataFrame(results)
print("\n--- Exercise 3 Results ---")
print(results_df)


# ==========================================
# EXERCISE 4: Visualize the Detected Anomalies
# ==========================================
plt.figure(figsize=(14, 6))
plt.plot(
    df["Date"],
    df["Sales"],
    label="Daily Sales"
)
plt.plot(
    df["Date"],
    df["Rolling_Mean"],
    label="Previous 7-Day Mean",
    linestyle="--"
)
plt.scatter(
    df.loc[df["Anomaly"], "Date"],
    df.loc[df["Anomaly"], "Sales"],
    color="red",
    label="Detected Anomalies",
    marker="x",
    s=100
)
plt.title("Daily Sales and Rolling Anomaly Detection")
plt.xlabel("Date")
plt.ylabel("Sales")
plt.legend()
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()
