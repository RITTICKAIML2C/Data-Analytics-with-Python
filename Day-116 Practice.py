# Step 1: Generate the dataset
# import pandas as pdimport numpy as npimport matplotlib.pyplot as pltfrom sklearn.ensemble import IsolationForestfrom sklearn.neighbors import LocalOutlierFactorfrom sklearn.preprocessing import StandardScalernp.random.seed(42)# Generate 300 normal customersnormal_customers = pd.DataFrame({    "Monthly_Spending": np.random.normal(5000, 1000, 300),    "Monthly_Visits": np.random.normal(8, 2, 300)})# Add 10 unusual customersanomalies = pd.DataFrame({    "Monthly_Spending": [        20000, 25000, 30000, 100, 200,        28000, 150, 35000, 1000, 40000    ],    "Monthly_Visits": [        40, 50, 60, 1, 1,        45, 1, 70, 35, 80    ]})df = pd.concat(    [normal_customers, anomalies],    ignore_index=True)df["Customer_ID"] = range(1, len(df) + 1)print(df.head())


# You now have 310 customers, including 10 deliberately unusual observations.

# These unusual observations are planted for learning purposes. In real business data, you would not automatically know which observations are genuine anomalies.
# Step 2: Scale the features
# features = ["Monthly_Spending", "Monthly_Visits"]scaler = StandardScaler()X_scaled = scaler.fit_transform(df[features])


# Why scale? Spending and visit frequency use different numerical ranges. Scaling prevents spending's larger numerical magnitude from dominating distance-based calculations such as LOF.

# Isolation Forest generally requires less attention to feature scaling than LOF, but using the same scaled features makes this comparison straightforward.
# Step 3: Apply Isolation Forest
# iso_model = IsolationForest(    n_estimators=100,    contamination=0.03,    random_state=42)df["Isolation_Forest"] = iso_model.fit_predict(X_scaled)print(df["Isolation_Forest"].value_counts())print("\nIsolation Forest anomalies:")print(    df.loc[        df["Isolation_Forest"] == -1,        ["Customer_ID", "Monthly_Spending", "Monthly_Visits"]    ])


# Interpretation:
# - 1: Classified as normal.
# - -1: Flagged as an anomaly.
# Step 4: Apply Local Outlier Factor
# lof_model = LocalOutlierFactor(    n_neighbors=20,    contamination=0.03)df["LOF"] = lof_model.fit_predict(X_scaled)print(df["LOF"].value_counts())print("\nLOF anomalies:")print(    df.loc[        df["LOF"] == -1,        ["Customer_ID", "Monthly_Spending", "Monthly_Visits"]    ])


# Compare the observations flagged by each algorithm.

# Don't expect the two models to identify exactly the same customers. Isolation Forest looks at how easily observations can be isolated, whereas LOF evaluates local density.
# Step 5: Compare the models
# iso_anomalies = set(    df.loc[df["Isolation_Forest"] == -1, "Customer_ID"])lof_anomalies = set(    df.loc[df["LOF"] == -1, "Customer_ID"])print("Isolation Forest anomaly count:", len(iso_anomalies))print("LOF anomaly count:", len(lof_anomalies))print("\nFlagged by both models:")print(sorted(iso_anomalies & lof_anomalies))print("\nFlagged only by Isolation Forest:")print(sorted(iso_anomalies - lof_anomalies))print("\nFlagged only by LOF:")print(sorted(lof_anomalies - iso_anomalies))


# Customers flagged by both models may deserve priority for investigation, but agreement does not establish fraud. Customers flagged by only one model may also be important.
# Step 6: Visualize the anomalies
# plt.figure(figsize=(10, 6))plt.scatter(    df["Monthly_Spending"],    df["Monthly_Visits"],    c=df["Isolation_Forest"],    cmap="coolwarm",    alpha=0.7)plt.xlabel("Monthly Spending")plt.ylabel("Monthly Visits")plt.title("Customer Anomaly Detection — Isolation Forest")plt.colorbar(label="Prediction: -1 = Anomaly, 1 = Normal")plt.show()


# Your task: Identify the unusual observations and describe the patterns that might explain why the model flagged them.
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler

np.random.seed(42)

# Generate 300 normal customers
normal_customers = pd.DataFrame({
    "Monthly_Spending": np.random.normal(5000, 1000, 300),
    "Monthly_Visits": np.random.normal(8, 2, 300)
})

# Add 10 unusual customers
anomalies = pd.DataFrame({
    "Monthly_Spending": [
        20000, 25000, 30000, 100, 200,
        28000, 150, 35000, 1000, 40000
    ],
    "Monthly_Visits": [
        40, 50, 60, 1, 1,
        45, 1, 70, 35, 80
    ]
})

df = pd.concat(
    [normal_customers, anomalies],
    ignore_index=True
)

df["Customer_ID"] = range(1, len(df) + 1)

print(df.head())
print("Dataset shape:", df.shape)

features = ["Monthly_Spending", "Monthly_Visits"]

scaler = StandardScaler()

X_scaled = scaler.fit_transform(df[features])

iso_model = IsolationForest(
    n_estimators=100,
    contamination=0.03,
    random_state=42
)

df["Isolation_Forest"] = iso_model.fit_predict(X_scaled)

print(df["Isolation_Forest"].value_counts())

print("\nIsolation Forest anomalies:")
print(
    df.loc[
        df["Isolation_Forest"] == -1,
        ["Customer_ID", "Monthly_Spending", "Monthly_Visits"]
    ]
)

lof_model = LocalOutlierFactor(
    n_neighbors=20,
    contamination=0.03
)

df["LOF"] = lof_model.fit_predict(X_scaled)

print(df["LOF"].value_counts())

print("\nLOF anomalies:")
print(
    df.loc[
        df["LOF"] == -1,
        ["Customer_ID", "Monthly_Spending", "Monthly_Visits"]
    ]
)

iso_anomalies = set(
    df.loc[df["Isolation_Forest"] == -1, "Customer_ID"]
)

lof_anomalies = set(
    df.loc[df["LOF"] == -1, "Customer_ID"]
)

print("Isolation Forest anomaly count:", len(iso_anomalies))
print("LOF anomaly count:", len(lof_anomalies))

print("\nFlagged by both models:")
print(sorted(iso_anomalies & lof_anomalies))

print("\nFlagged only by Isolation Forest:")
print(sorted(iso_anomalies - lof_anomalies))

print("\nFlagged only by LOF:")
print(sorted(lof_anomalies - iso_anomalies))

plt.figure(figsize=(10, 6))

plt.scatter(
    df["Monthly_Spending"],
    df["Monthly_Visits"],
    c=df["Isolation_Forest"],
    cmap="coolwarm",
    alpha=0.7
)

plt.xlabel("Monthly Spending")
plt.ylabel("Monthly Visits")
plt.title("Customer Anomaly Detection — Isolation Forest")
plt.colorbar(label="Prediction: -1 = Anomaly, 1 = Normal")

plt.show()

fig, axes = plt.subplots(1, 2, figsize=(14, 6))

# Isolation Forest plot
axes[0].scatter(df["Monthly_Spending"], df["Monthly_Visits"], c=df["Isolation_Forest"], cmap="coolwarm", alpha=0.7)
axes[0].set_title("Isolation Forest")
axes[0].set_xlabel("Monthly Spending")
axes[0].set_ylabel("Monthly Visits")

# LOF plot
axes[1].scatter(df["Monthly_Spending"], df["Monthly_Visits"], c=df["LOF"], cmap="coolwarm", alpha=0.7)
axes[1].set_title("Local Outlier Factor (LOF)")
axes[1].set_xlabel("Monthly Spending")
axes[1].set_ylabel("Monthly Visits")

plt.tight_layout()
plt.show()
