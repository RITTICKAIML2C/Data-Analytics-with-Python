# # Business scenario: E-commerce customer segmentation
# Your tasks
# A. Data preparation
# - Inspect the dataset.
# - Select Annual_Income, Spending_Score, and Purchase_Frequency.
# - Standardize the three features.
# B. Select K
# - Calculate inertia for K values from 2 through 6.
# - Calculate silhouette scores.
# - Compare the results.
# C. Build the segmentation
# - Fit a K-Means model using your selected K.
# - Add the cluster labels to the dataset.
# - Report the number of customers in each cluster.
# D. Profile each segment
# For every cluster, calculate:
# - Average annual income
# - Average spending score
# - Average purchase frequency
# Give each cluster a meaningful business label, such as high-value frequent buyers or low-spending occasional buyers, but only when supported by the actual cluster profile.
# E. Recommend business actions
# Write three recommendations explaining how the company could use the segments to improve its marketing strategy.
# Bonus challenge ⭐
# Explain two limitations of K-Means clustering.
# Consider:
# - Sensitivity to outliers
# - The need to choose K
# - Sensitivity to feature scaling
# - Difficulty identifying clusters with irregular shapes

import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# Load dataset
df = pd.DataFrame({
    "Customer_ID": range(1, 21),
    "Annual_Income": [
        25000, 28000, 30000, 32000, 35000,
        40000, 42000, 45000, 48000, 50000,
        55000, 58000, 60000, 65000, 70000,
        75000, 80000, 85000, 90000, 95000
    ],
    "Spending_Score": [
        20, 25, 18, 30, 28,
        45, 50, 48, 55, 52,
        70, 75, 72, 78, 80,
        35, 30, 25, 20, 18
    ],
    "Purchase_Frequency": [
        2, 3, 2, 4, 3,
        5, 6, 5, 7, 6,
        9, 10, 9, 11, 12,
        4, 3, 2, 2, 1
    ]
})

print("--- DATASET PREVIEW ---")
print(df.head())

# ----------------------------------------
# A. DATA PREPARATION
# ----------------------------------------
X = df[["Annual_Income", "Spending_Score", "Purchase_Frequency"]]

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ----------------------------------------
# B. SELECT K (2 through 6)
# ----------------------------------------
inertias = []
silhouette_scores = []
k_values = range(2, 7)

for k in k_values:
    kmeans = KMeans(n_clusters=k, random_state=42, n_init=10)
    labels = kmeans.fit_predict(X_scaled)
    inertias.append(kmeans.inertia_)
    silhouette_scores.append(silhouette_score(X_scaled, labels))

results = pd.DataFrame({
    "K": list(k_values),
    "Inertia": inertias,
    "Silhouette_Score": silhouette_scores
})

print("\n--- K SELECTION RESULTS ---")
print(results.round(4).to_string(index=False))

# Automatically select K with the highest silhouette score
best_k = int(results.loc[results["Silhouette_Score"].idxmax(), "K"])
print(f"\nSelected Optimal K: {best_k}")

# ----------------------------------------
# C. BUILD THE SEGMENTATION
# ----------------------------------------
kmeans_final = KMeans(n_clusters=best_k, random_state=42, n_init=10)
df["Cluster"] = kmeans_final.fit_predict(X_scaled)

print("\n--- C. CLUSTER COUNTS ---")
print(df["Cluster"].value_counts().sort_index())

# ----------------------------------------
# D. PROFILE EACH SEGMENT
# ----------------------------------------
profiles = df.groupby("Cluster")[["Annual_Income", "Spending_Score", "Purchase_Frequency"]].mean().round(2)
print("\n--- D. CLUSTER PROFILES ---")
print(profiles)
