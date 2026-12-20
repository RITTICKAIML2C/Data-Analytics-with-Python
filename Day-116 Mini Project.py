# Part 3 — Mini Project: Customer Anomaly Investigation
# Business scenario
# An e-commerce company wants to identify customers whose spending and purchase frequency differ from typical customer behavior.

# The analytics team wants to flag unusual customers for investigation without automatically labeling them as fraudulent.
# Your objectives
# Task 1 — Apply both algorithms

# Use the dataset from the practice section to run:
# - Isolation Forest with contamination=0.03.
# - LOF with n_neighbors=20 and contamination=0.03.
# Task 2 — Experiment with parameters

# Run these Isolation Forest configurations:
# Experiment	n_estimators	contamination
# A	100	0.02
# B	100	0.03
# C	200	0.05


# For LOF, compare:
# Experiment	n_neighbors	contamination
# A	10	0.03
# B	20	0.03
# C	35	0.03


# For each experiment, record the number of flagged anomalies and examine which customers were flagged.

# Task 3 — Investigate the results

# Create a table containing:
# - Customer ID
# - Monthly spending
# - Monthly visits
# - Isolation Forest prediction
# - LOF prediction
# - Whether both models flagged the customer
# Task 4 — Make business recommendations

# Answer these questions:
# 1. Which customers should be investigated first, and why?
# 2. Why might an unusually high-spending customer be legitimate?
# 3. What additional data would help distinguish fraud from legitimate unusual behavior?
# 4. What risks arise if the company investigates too many false positives?
# 5. How could the company evaluate anomaly detection if confirmed fraud labels later become available?
# Task 5 — Bonus challenge 🏆

# Calculate the overlap between the two models' flagged customers:
# \[
# \text{Overlap Rate} =
# \frac{\text{Customers flagged by both models}}
# {\text{Customers flagged by either model}}
# \times 100
# \]
# Interpret what the overlap tells you—and, just as importantly, what it cannot tell you.

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest
from sklearn.neighbors import LocalOutlierFactor
from sklearn.preprocessing import StandardScaler

# Re-generate the dataset
np.random.seed(42)
normal_customers = pd.DataFrame({
    "Monthly_Spending": np.random.normal(5000, 1000, 300),
    "Monthly_Visits": np.random.normal(8, 2, 300)
})
anomalies = pd.DataFrame({
    "Monthly_Spending": [20000, 25000, 30000, 100, 200, 28000, 150, 35000, 1000, 40000],
    "Monthly_Visits": [40, 50, 60, 1, 1, 45, 1, 70, 35, 80]
})
df = pd.concat([normal_customers, anomalies], ignore_index=True)
df["Customer_ID"] = range(1, len(df) + 1)

# Feature Scaling
X_scaled = StandardScaler().fit_transform(df[["Monthly_Spending", "Monthly_Visits"]])

# --- Task 2: Isolation Forest Experiments ---
# Exp A: n_estimators=100, contamination=0.02 (approx 6 anomalies)
# Exp B: n_estimators=100, contamination=0.03 (approx 9-10 anomalies)
# Exp C: n_estimators=200, contamination=0.05 (approx 15 anomalies)
if_configs = [
    (100, 0.02, "IF_ExpA"),
    (100, 0.03, "IF_ExpB"),
    (200, 0.05, "IF_ExpC")
]
for n_est, cont, col_name in if_configs:
    model = IsolationForest(n_estimators=n_est, contamination=cont, random_state=42)
    df[col_name] = model.fit_predict(X_scaled)

# --- Task 2: LOF Experiments ---
# Exp A: n_neighbors=10, contamination=0.03
# Exp B: n_neighbors=20, contamination=0.03
# Exp C: n_neighbors=35, contamination=0.03
lof_configs = [
    (10, 0.03, "LOF_ExpA"),
    (20, 0.03, "LOF_ExpB"),
    (35, 0.03, "LOF_ExpC")
]
for n_neigh, cont, col_name in lof_configs:
    model = LocalOutlierFactor(n_neighbors=n_neigh, contamination=cont)
    df[col_name] = model.fit_predict(X_scaled)

# View counts of anomalies detected across experiments
print("Isolation Forest Exp B counts:")
print(df["IF_ExpB"].value_counts())
print("\nLOF Exp B counts:")
print(df["LOF_ExpB"].value_counts())

iso_anomalies = set(df.loc[df["IF_ExpB"] == -1, "Customer_ID"])
lof_anomalies = set(df.loc[df["LOF_ExpB"] == -1, "Customer_ID"])

both = len(iso_anomalies.intersection(lof_anomalies))
either = len(iso_anomalies.union(lof_anomalies))

overlap_rate = (both / either) * 100
print(f"Overlap Rate: {overlap_rate:.2f}%")
