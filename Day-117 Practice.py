# Task: Detect unusual transaction amounts
# We'll generate transaction data and deliberately introduce several unusually large and small values.
# Step 1: Generate the dataset
# import pandas as pdimport numpy as npimport matplotlib.pyplot as pltnp.random.seed(42)# Generate 200 regular transaction amountsregular_transactions = np.random.normal(    loc=1000,    scale=150,    size=200)# Add deliberately unusual transactionsunusual_transactions = np.array([    50, 80, 100, 1800, 2000, 2500])transactions = np.concatenate([    regular_transactions,    unusual_transactions])df = pd.DataFrame({    "Transaction_ID": range(1, len(transactions) + 1),    "Transaction_Amount": transactions})print("Dataset shape:", df.shape)print(df.head())


# You now have 206 transactions.

# For this exercise, the six additional values are deliberately unusual. In real-world data, unusual transactions would not automatically be known in advance.
# Step 2: Detect outliers using Z-scores
# mean_amount = df["Transaction_Amount"].mean()std_amount = df["Transaction_Amount"].std(ddof=0)df["Z_Score"] = (    df["Transaction_Amount"] - mean_amount) / std_amountdf["Z_Anomaly"] = (    df["Z_Score"].abs() > 3)print(    df.loc[        df["Z_Anomaly"],        ["Transaction_ID", "Transaction_Amount", "Z_Score"]    ])print("Z-score anomaly count:", df["Z_Anomaly"].sum())


# Here, we use a population-style standard deviation with ddof=0 for consistency in this exercise.

# Your task: Check which observations exceed the threshold of three standard deviations.
# Step 3: Detect outliers using IQR
# Q1 = df["Transaction_Amount"].quantile(0.25)Q3 = df["Transaction_Amount"].quantile(0.75)IQR = Q3 - Q1lower_bound = Q1 - 1.5 * IQRupper_bound = Q3 + 1.5 * IQRdf["IQR_Anomaly"] = (    (df["Transaction_Amount"] < lower_bound) |    (df["Transaction_Amount"] > upper_bound))print("Q1:", round(Q1, 2))print("Q3:", round(Q3, 2))print("IQR:", round(IQR, 2))print("Lower bound:", round(lower_bound, 2))print("Upper bound:", round(upper_bound, 2))print("\nIQR anomalies:")print(    df.loc[        df["IQR_Anomaly"],        ["Transaction_ID", "Transaction_Amount"]    ])print("IQR anomaly count:", df["IQR_Anomaly"].sum())


# Unlike the Z-score method, IQR does not rely on the mean and standard deviation.
# Step 4: Detect outliers using Modified Z-scores
# median_amount = df["Transaction_Amount"].median()mad = np.median(    np.abs(        df["Transaction_Amount"] - median_amount    ))if mad > 0:    df["Modified_Z"] = (        0.6745 *        (df["Transaction_Amount"] - median_amount) /        mad    )    df["Modified_Z_Anomaly"] = (        df["Modified_Z"].abs() > 3.5    )    print("\nModified Z-score anomalies:")    print(        df.loc[            df["Modified_Z_Anomaly"],            ["Transaction_ID", "Transaction_Amount", "Modified_Z"]        ]    )    print(        "Modified Z-score anomaly count:",        df["Modified_Z_Anomaly"].sum()    )else:    print(        "MAD is zero. Modified Z-scores cannot be "        "calculated directly with this formula."


# This approach is less sensitive to extreme values because it uses the median and MAD.
# Step 5: Compare all three methods
# comparison = pd.DataFrame({    "Method": [        "Z-Score",        "IQR",        "Modified Z-Score"    ],    "Anomaly_Count": [        df["Z_Anomaly"].sum(),        df["IQR_Anomaly"].sum(),        df["Modified_Z_Anomaly"].sum()    ]})print(comparison)


# Next, identify which observations were flagged by multiple methods:
# df["Flagged_By_All"] = (    df["Z_Anomaly"] &    df["IQR_Anomaly"] &    df["Modified_Z_Anomaly"])df["Flagged_By_Any"] = (    df["Z_Anomaly"] |    df["IQR_Anomaly"] |    df["Modified_Z_Anomaly"])print(    "Flagged by all three methods:",    df["Flagged_By_All"].sum())print(    "Flagged by at least one method:",    df["Flagged_By_Any"].sum())


# Step 6: Visualize the distribution
# plt.figure(figsize=(10, 6))plt.boxplot(df["Transaction_Amount"])plt.title("Transaction Amounts — Box Plot")plt.ylabel("Transaction Amount")plt.show()


# The box plot helps you visually inspect the distribution and identify values beyond the conventional IQR boundaries.

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# Step 1: Generate the dataset
np.random.seed(42)

# Generate 200 regular transaction amounts
regular_transactions = np.random.normal(
    loc=1000,
    scale=150,
    size=200
)

# Add deliberately unusual transactions
unusual_transactions = np.array([50, 80, 100, 1800, 2000, 2500])
transactions = np.concatenate([
    regular_transactions,
    unusual_transactions
])

df = pd.DataFrame({
    "Transaction_ID": range(1, len(transactions) + 1),
    "Transaction_Amount": transactions
})

print("Dataset shape:", df.shape)
print(df.head())
print("-" * 40)

# Step 2: Detect outliers using Z-scores
mean_amount = df["Transaction_Amount"].mean()
std_amount = df["Transaction_Amount"].std(ddof=0)

df["Z_Score"] = (df["Transaction_Amount"] - mean_amount) / std_amount
df["Z_Anomaly"] = df["Z_Score"].abs() > 3

print("\nZ-Score Anomalies:")
print(
    df.loc[
        df["Z_Anomaly"],
        ["Transaction_ID", "Transaction_Amount", "Z_Score"]
    ]
)
print("Z-score anomaly count:", df["Z_Anomaly"].sum())
print("-" * 40)

# Step 3: Detect outliers using IQR
Q1 = df["Transaction_Amount"].quantile(0.25)
Q3 = df["Transaction_Amount"].quantile(0.75)
IQR = Q3 - Q1
lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

df["IQR_Anomaly"] = (
    (df["Transaction_Amount"] < lower_bound) |
    (df["Transaction_Amount"] > upper_bound)
)

print(f"Q1: {round(Q1, 2)}")
print(f"Q3: {round(Q3, 2)}")
print(f"IQR: {round(IQR, 2)}")
print(f"Lower bound: {round(lower_bound, 2)}")
print(f"Upper bound: {round(upper_bound, 2)}")
print("\nIQR Anomalies:")
print(
    df.loc[
        df["IQR_Anomaly"],
        ["Transaction_ID", "Transaction_Amount"]
    ]
)
print("IQR anomaly count:", df["IQR_Anomaly"].sum())
print("-" * 40)

# Step 4: Detect outliers using Modified Z-scores
median_amount = df["Transaction_Amount"].median()
mad = np.median(
    np.abs(
        df["Transaction_Amount"] - median_amount
    )
)

if mad > 0:
    df["Modified_Z"] = (
        0.6745 *
        (df["Transaction_Amount"] - median_amount) /
        mad
    )
    df["Modified_Z_Anomaly"] = (
        df["Modified_Z"].abs() > 3.5
    )
    print("\nModified Z-score Anomalies:")
    print(
        df.loc[
            df["Modified_Z_Anomaly"],
            ["Transaction_ID", "Transaction_Amount", "Modified_Z"]
        ]
    )
    print("Modified Z-score anomaly count:", df["Modified_Z_Anomaly"].sum())
else:
    df["Modified_Z_Anomaly"] = False
    print("MAD is zero. Modified Z-scores cannot be calculated directly with this formula.")

print("-" * 40)

# Step 5: Compare all three methods
comparison = pd.DataFrame({
    "Method": [
        "Z-Score",
        "IQR",
        "Modified Z-Score"
    ],
    "Anomaly_Count": [
        df["Z_Anomaly"].sum(),
        df["IQR_Anomaly"].sum(),
        df["Modified_Z_Anomaly"].sum()
    ]
})
print("\nMethod Comparison:")
print(comparison)

df["Flagged_By_All"] = (
    df["Z_Anomaly"] &
    df["IQR_Anomaly"] &
    df["Modified_Z_Anomaly"]
)
df["Flagged_By_Any"] = (
    df["Z_Anomaly"] |
    df["IQR_Anomaly"] |
    df["Modified_Z_Anomaly"]
)

print("Flagged by all three methods:", df["Flagged_By_All"].sum())
print("Flagged by at least one method:", df["Flagged_By_Any"].sum())
print("-" * 40)

# Step 6: Visualize the distribution
plt.figure(figsize=(10, 6))
plt.boxplot(df["Transaction_Amount"], vert=True, patch_artist=True)
plt.title("Transaction Amounts — Box Plot")
plt.ylabel("Transaction Amount")
plt.grid(axis='y', linestyle='--', alpha=0.7)
plt.show()
