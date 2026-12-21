# # Mini Project: Retail Transaction Anomaly Analysis
# Business scenario
# A retail company wants to identify unusual transaction amounts before they affect financial reporting.

# The finance team has noticed occasional unusually small and large transactions and wants to investigate them.

# Your job is to build a simple statistical anomaly-detection workflow and recommend appropriate actions.
# Task 1: Compare the methods
# Run all three methods:
# 1. Z-score with a threshold of 3.
# 2. IQR with the conventional 1.5 multiplier.
# 3. Modified Z-score with a threshold of 3.5.
# Create a summary table containing:
# - Method name.
# - Number of anomalies.
# - Lowest flagged transaction amount.
# - Highest flagged transaction amount.
# Task 2: Investigate flagged transactions
# Create a table containing:
# Transaction_ID	Transaction_Amount	Z_Anomaly	IQR_Anomaly	Modified_Z_Anomaly


# Include transactions flagged by at least one method.
# Task 3: Experiment with thresholds
# Try the following configurations.

# Z-score thresholds:
# - 2.0
# - 2.5
# - 3.0
# IQR multipliers:
# - 1.0
# - 1.5
# - 2.0
# For Modified Z-score, compare thresholds of 3.0, 3.5, and 4.0.

# Record how the number of flagged transactions changes.
# Task 4: Answer the business questions
# 1. Which method identified the most anomalies?
# 2. Why might the methods produce different results?
# 3. Which method would you initially recommend for transaction amounts, and why?
# 4. Why shouldn't an unusually large transaction automatically be treated as fraud?
# 5. What additional information would help validate an unusual transaction?
# 6. How could seasonality or promotional events affect anomaly detection?
# 7. What would you do if the transaction amounts were strongly right-skewed?
# Task 5: Bonus challenge 🏆
# Calculate the percentage of transactions flagged by all three methods:
# \[
# \text{Agreement Rate}=
# \frac{\text{Transactions flagged by all three methods}}
# {\text{Transactions flagged by at least one method}}
# \times100
# \]
# Explain what this agreement rate reveals about the methods' results and why it does not measure actual anomaly-detection accuracy.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# --- Setup Dataset ---
np.random.seed(42)
regular_transactions = np.random.normal(loc=1000, scale=150, size=200)
unusual_transactions = np.array([50, 80, 100, 1800, 2000, 2500])
transactions = np.concatenate([regular_transactions, unusual_transactions])

df = pd.DataFrame({
    "Transaction_ID": range(1, len(transactions) + 1),
    "Transaction_Amount": transactions
})

# --- Calculate Base Statistical Metrics ---
mean_amount = df["Transaction_Amount"].mean()
std_amount = df["Transaction_Amount"].std(ddof=0)
df["Z_Score"] = (df["Transaction_Amount"] - mean_amount) / std_amount
df["Z_Anomaly"] = df["Z_Score"].abs() > 3

Q1 = df["Transaction_Amount"].quantile(0.25)
Q3 = df["Transaction_Amount"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR
df["IQR_Anomaly"] = (
    (df["Transaction_Amount"] < lower_bound) |
    (df["Transaction_Amount"] > upper_bound)
)

median_amount = df["Transaction_Amount"].median()
mad = np.median(np.abs(df["Transaction_Amount"] - median_amount))
if mad > 0:
    df["Modified_Z"] = 0.6745 * (df["Transaction_Amount"] - median_amount) / mad
    df["Modified_Z_Anomaly"] = df["Modified_Z"].abs() > 3.5
else:
    df["Modified_Z"] = 0
    df["Modified_Z_Anomaly"] = False

# --- Task 1: Summary Table Comparison ---
methods_data = []
for name, col in [("Z-Score", "Z_Anomaly"), ("IQR", "IQR_Anomaly"), ("Modified Z-Score", "Modified_Z_Anomaly")]:
    subset = df[df[col]]
    methods_data.append({
        "Method": name,
        "Anomaly_Count": subset.shape[0],
        "Lowest_Flagged": subset["Transaction_Amount"].min() if not subset.empty else None,
        "Highest_Flagged": subset["Transaction_Amount"].max() if not subset.empty else None
    })
task1_df = pd.DataFrame(methods_data)
print("=== TASK 1: Method Comparison Summary Table ===")
print(task1_df.to_string(index=False))
print("\n" + "="*50 + "\n")

# --- Task 2: Investigate Flagged Transactions ---
df["Flagged_By_Any"] = df["Z_Anomaly"] | df["IQR_Anomaly"] | df["Modified_Z_Anomaly"]
task2_df = df[df["Flagged_By_Any"]][[
    "Transaction_ID", "Transaction_Amount", 
    "Z_Anomaly", "IQR_Anomaly", "Modified_Z_Anomaly"
]]
print("=== TASK 2: Transactions Flagged by at Least One Method ===")
print(task2_df.to_string(index=False))
print("\n" + "="*50 + "\n")

# --- Task 3: Experiment with Thresholds ---
print("=== TASK 3: Threshold Experimentation ===")
print("1. Z-score thresholds:")
for t in [2.0, 2.5, 3.0]:
    cnt = (df["Z_Score"].abs() > t).sum()
    print(f"   Threshold {t}: {cnt} anomalies")

print("\n2. IQR multipliers:")
for m in [1.0, 1.5, 2.0]:
    lb = Q1 - m * IQR
    ub = Q3 + m * IQR
    cnt = ((df["Transaction_Amount"] < lb) | (df["Transaction_Amount"] > ub)).sum()
    print(f"   Multiplier {m} (Lower: {lb:.2f}, Upper: {ub:.2f}): {cnt} anomalies")

print("\n3. Modified Z-score thresholds:")
for t in [3.0, 3.5, 4.0]:
    cnt = (df["Modified_Z"].abs() > t).sum()
    print(f"   Threshold {t}: {cnt} anomalies")
print("\n" + "="*50 + "\n")

# --- Task 5: Bonus Challenge — Agreement Rate ---
all_three = (df["Z_Anomaly"] & df["IQR_Anomaly"] & df["Modified_Z_Anomaly"]).sum()
any_one = df["Flagged_By_Any"].sum()
agreement_rate = (all_three / any_one) * 100

print("=== TASK 5: Bonus Challenge (Agreement Rate) ===")
print(f"Flagged by all three methods: {all_three}")
print(f"Flagged by at least one method: {any_one}")
print(f"Agreement Rate: {agreement_rate:.2f}%")
print("="*50)
