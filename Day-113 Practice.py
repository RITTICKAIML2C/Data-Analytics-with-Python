# # Run the code and answer these questions:
# 1. Which K has the highest silhouette score?
# 2. How does inertia change as K increases?
# 3. How many customers belong to each cluster?
# 4. Describe the average income index and spending score for each cluster.
# 5. Why did we scale the features before applying K-Means?
# 6. Why shouldn't we automatically assume that the K with the highest silhouette score is the best business solution?

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score

# ---------------------------------------
# 1. CREATE SYNTHETIC CUSTOMER DATA
# ---------------------------------------

X, _ = make_blobs(
    n_samples=300,
    centers=4,
    n_features=2,
    cluster_std=1.5,
    random_state=42
)

df = pd.DataFrame(
    X,
    columns=["Annual_Income_Index", "Spending_Score"]
)

print("Dataset shape:", df.shape)
print("\nDataset preview:")
print(df.head())

# ---------------------------------------
# 2. SCALE THE FEATURES
# ---------------------------------------

scaler = StandardScaler()

X_scaled = scaler.fit_transform(df)

# ---------------------------------------
# 3. FIND A SUITABLE K
# ---------------------------------------

inertias = []
silhouette_scores = []
k_values = range(2, 8)

for k in k_values:

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    inertias.append(model.inertia_)

    silhouette_scores.append(
        silhouette_score(X_scaled, labels)
    )

results = pd.DataFrame({
    "K": list(k_values),
    "Inertia": inertias,
    "Silhouette_Score": silhouette_scores
})

print("\nK SELECTION RESULTS")
print(results.round(4))

# ---------------------------------------
# 4. TRAIN FINAL K-MEANS MODEL
# ---------------------------------------

best_k = int(
    results.loc[
        results["Silhouette_Score"].idxmax(),
        "K"
    ]
)

print("\nK with highest silhouette score:", best_k)

kmeans = KMeans(
    n_clusters=best_k,
    random_state=42,
    n_init=10
)

df["Cluster"] = kmeans.fit_predict(X_scaled)

# ---------------------------------------
# 5. ANALYZE THE CLUSTERS
# ---------------------------------------

print("\nCLUSTER COUNTS")
print(df["Cluster"].value_counts().sort_index())

print("\nCLUSTER PROFILES")
print(
    df.groupby("Cluster")[
        ["Annual_Income_Index", "Spending_Score"]
    ].mean().round(2)
)

# ---------------------------------------
# 6. VISUALIZE THE CLUSTERS
# ---------------------------------------

plt.figure(figsize=(8, 5))

for cluster in sorted(df["Cluster"].unique()):

    cluster_data = df[df["Cluster"] == cluster]

    plt.scatter(
        cluster_data["Annual_Income_Index"],
        cluster_data["Spending_Score"],
        label=f"Cluster {cluster}"
    )

plt.xlabel("Annual Income Index")
plt.ylabel("Spending Score")
plt.title("K-Means Customer Segmentation")
plt.legend()
plt.tight_layout()
plt.show()


# 
# 1. Highest silhouette score: $K=4$ achieves the highest silhouette score because the synthetic dataset was generated with 4 distinct centers.2. Inertia change: Inertia consistently decreases as $K$ increases because adding more clusters inherently reduces the distance from points to their nearest centroids.3. Cluster counts: The 300 customers are distributed across the 4 clusters (roughly 70 to 80 customers per cluster).4. Cluster profiles: Each cluster represents a distinct customer segment defined by unique combinations of high or low annual income indices and spending scores.5. Feature scaling: Scaling prevents features with larger numerical ranges from disproportionately dominating the Euclidean distance calculations.6. Business vs. statistical solution: Statistical metrics like silhouette scores do not account for business interpretability, actionability, or operational feasibility
