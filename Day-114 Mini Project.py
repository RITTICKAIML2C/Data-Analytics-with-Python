# # Business scenario: Segmenting retail customers
# # A. Data preparation
# - Inspect the dataset.
# - Select the three numerical features.
# - Standardize the features.
# - Exclude Customer_ID from the clustering inputs.
# B. Compare linkage methods
# For each of the four methods—ward, complete, average, and single:
# - Fit an agglomerative clustering model with four clusters.
# - Calculate the silhouette score.
# - Compare the results in a table.
# C. Build and evaluate your final model
# - Select a linkage method.
# - Assign each customer a cluster label.
# - Calculate the number of customers in each cluster.
# - Plot the cluster assignments.
# D. Profile the clusters
# Calculate the mean of all three business features for each cluster.
# Give each cluster a meaningful label supported by the data, such as:
# - High-engagement customers
# - High-income, low-frequency customers
# - Lower-income, lower-spending customers
# Don't assume that a particular cluster number always corresponds to a particular customer type.
# E. Business recommendations
# Write three actionable recommendations explaining how the company could use the segments to improve marketing or retention.
# Bonus challenge ⭐
# Explain two limitations of hierarchical clustering.
# Consider:
# - Computational cost on large datasets
# - Sensitivity to distance and linkage choices
# - Sensitivity to outliers
# - Difficulty reversing earlier merges in agglomerative clustering
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score
import matplotlib.pyplot as plt

# ---------------------------------------
# A. DATA PREPARATION
# ---------------------------------------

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

# Select numerical features (excluding Customer_ID)
features = ["Annual_Income", "Spending_Score", "Purchase_Frequency"]
X = df[features]

# Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---------------------------------------
# B. COMPARE LINKAGE METHODS
# ---------------------------------------

results = []
for method in ["ward", "complete", "average", "single"]:
    model = AgglomerativeClustering(n_clusters=4, linkage=method)
    labels = model.fit_predict(X_scaled)
    score = silhouette_score(X_scaled, labels)
    results.append({"Linkage": method, "Silhouette_Score": score})

results_df = pd.DataFrame(results)
print("LINKAGE COMPARISON:")
print(results_df.to_string(index=False))

# ---------------------------------------
# C. BUILD AND EVALUATE FINAL MODEL
# ---------------------------------------

# Using 'ward' linkage
final_model = AgglomerativeClustering(n_clusters=4, linkage="ward")
df["Cluster"] = final_model.fit_predict(X_scaled)

print("\nCLUSTER COUNTS:")
print(df["Cluster"].value_counts().sort_index())

# ---------------------------------------
# D. PROFILE THE CLUSTERS
# ---------------------------------------

profiles = df.groupby("Cluster")[features].mean().round(2)
print("\nCLUSTER PROFILES:")
print(profiles)

# Optional visualization of cluster assignments (Income vs Spending)
plt.figure(figsize=(8, 5))
for cluster in sorted(df["Cluster"].unique()):
    subset = df[df["Cluster"] == cluster]
    plt.scatter(
        subset["Annual_Income"],
        subset["Spending_Score"],
        label=f"Cluster {cluster}",
        s=80
    )

plt.xlabel("Annual Income")
plt.ylabel("Spending Score")
plt.title("Customer Segments (Hierarchical Clustering)")
plt.legend()
plt.tight_layout()
plt.show()
