# # Run the code and answer the following:
# # 1. What does a dendrogram tell you about the relationship between observations?
# # 2. Which linkage method produces the highest silhouette score?
# # 3. How many customers are assigned to each cluster?
# # 4. What do the cluster profiles tell you about the groups?
# # 5. Why is feature scaling important for hierarchical clustering?
# # 6. How does hierarchical clustering differ from K-Means?
# # 7. Why might single linkage produce long, chain-like clusters?
import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import AgglomerativeClustering
from sklearn.metrics import silhouette_score

from scipy.cluster.hierarchy import linkage, dendrogram

# ---------------------------------------
# 1. CREATE SYNTHETIC CUSTOMER DATA
# ---------------------------------------

X, _ = make_blobs(
    n_samples=150,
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
# 3. CREATE A DENDROGRAM
# ---------------------------------------

# Ward linkage is appropriate for Euclidean distances.
Z = linkage(X_scaled, method="ward")

plt.figure(figsize=(12, 6))

dendrogram(
    Z,
    truncate_mode="lastp",
    p=30,
    leaf_rotation=90
)

plt.title("Hierarchical Clustering Dendrogram")
plt.xlabel("Cluster or Observation")
plt.ylabel("Merge Distance")
plt.tight_layout()
plt.show()

# ---------------------------------------
# 4. COMPARE LINKAGE METHODS
# ---------------------------------------

results = []

for method in ["ward", "complete", "average", "single"]:

    model = AgglomerativeClustering(
        n_clusters=4,
        linkage=method
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(X_scaled, labels)

    results.append({
        "Linkage": method,
        "Silhouette_Score": score
    })

results_df = pd.DataFrame(results)

print("\nLINKAGE COMPARISON")
print(
    results_df.sort_values(
        "Silhouette_Score",
        ascending=False
    ).round(4).to_string(index=False)
)

# ---------------------------------------
# 5. FIT FINAL MODEL
# ---------------------------------------

final_model = AgglomerativeClustering(
    n_clusters=4,
    linkage="ward"
)

df["Cluster"] = final_model.fit_predict(X_scaled)

# ---------------------------------------
# 6. CLUSTER COUNTS
# ---------------------------------------

print("\nCLUSTER COUNTS")
print(df["Cluster"].value_counts().sort_index())

# ---------------------------------------
# 7. CLUSTER PROFILES
# ---------------------------------------

print("\nCLUSTER PROFILES")

profiles = df.groupby("Cluster")[
    ["Annual_Income_Index", "Spending_Score"]
].mean().round(2)

print(profiles)

# ---------------------------------------
# 8. VISUALIZE THE CLUSTERS
# ---------------------------------------

plt.figure(figsize=(8, 5))

for cluster in sorted(df["Cluster"].unique()):

    subset = df[df["Cluster"] == cluster]

    plt.scatter(
        subset["Annual_Income_Index"],
        subset["Spending_Score"],
        label=f"Cluster {cluster}"
    )

plt.xlabel("Annual Income Index")
plt.ylabel("Spending Score")
plt.title("Hierarchical Customer Segmentation")
plt.legend()
plt.tight_layout()
plt.show()

# A dendrogram visually represents the hierarchical merging of observations and clusters based on distance.The ward linkage method produces the highest silhouette score (0.6807).Cluster counts are: Cluster 0: 34, Cluster 1: 41, Cluster 2: 38, Cluster 3: 37.Cluster profiles show distinct customer segments defined by unique average combinations of annual income and spending scores.Feature scaling prevents features with larger numerical ranges from disproportionately dominating distance calculations.Hierarchical clustering builds a nested tree of clusters without requiring $K$ to be predetermined, unlike K-Means.Single linkage creates chain-like clusters because it merges clusters based solely on the minimum distance between nearest neighbors.
