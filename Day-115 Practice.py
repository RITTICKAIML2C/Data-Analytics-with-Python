# How many clusters did DBSCAN identify?
# How many observations were classified as noise?
# What does the label -1 mean?
# What happens if you increase eps from 0.25 to 0.5?
# What happens if you increase min_samples from 5 to 10?
# Why did we standardize the features?
# Why shouldn't every noise point automatically be considered fraudulent or problematic?
# What are two limitations of DBSCAN?

import pandas as pd
import matplotlib.pyplot as plt

from sklearn.datasets import make_blobs
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import DBSCAN
from sklearn.metrics import silhouette_score

# ---------------------------------------
# 1. CREATE SYNTHETIC CUSTOMER DATA
# ---------------------------------------

X, _ = make_blobs(
    n_samples=250,
    centers=3,
    n_features=2,
    cluster_std=0.7,
    random_state=42
)

df = pd.DataFrame(
    X,
    columns=["Spending_Index", "Purchase_Frequency"]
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
# 3. APPLY DBSCAN
# ---------------------------------------

dbscan = DBSCAN(
    eps=0.25,
    min_samples=5
)

labels = dbscan.fit_predict(X_scaled)

df["Cluster"] = labels

# ---------------------------------------
# 4. ANALYZE CLUSTER ASSIGNMENTS
# ---------------------------------------

print("\nCLUSTER COUNTS")
print(df["Cluster"].value_counts().sort_index())

# DBSCAN uses -1 to indicate noise.
noise_count = (df["Cluster"] == -1).sum()

print("\nNumber of noise points:", noise_count)

cluster_labels = set(labels) - {-1}

print("Number of detected clusters:", len(cluster_labels))

# ---------------------------------------
# 5. CALCULATE SILHOUETTE SCORE
# ---------------------------------------

# Calculate only when there are at least two clusters
# and not every observation belongs to its own cluster.

if 2 <= len(cluster_labels) < len(df):

    non_noise_mask = labels != -1

    if len(set(labels[non_noise_mask])) >= 2:
        score = silhouette_score(
            X_scaled[non_noise_mask],
            labels[non_noise_mask]
        )

        print("\nSilhouette Score (non-noise points):", round(score, 4))

    else:
        print("\nSilhouette score unavailable: fewer than two non-noise clusters.")

else:
    print("\nSilhouette score unavailable: DBSCAN did not produce multiple clusters.")

# ---------------------------------------
# 6. VISUALIZE CLUSTERS AND NOISE
# ---------------------------------------

plt.figure(figsize=(9, 6))

for cluster in sorted(df["Cluster"].unique()):

    subset = df[df["Cluster"] == cluster]

    if cluster == -1:
        label_name = "Noise"
    else:
        label_name = f"Cluster {cluster}"

    plt.scatter(
        subset["Spending_Index"],
        subset["Purchase_Frequency"],
        label=label_name
    )

plt.xlabel("Spending Index")
plt.ylabel("Purchase Frequency")
plt.title("DBSCAN Customer Clustering")
plt.legend()
plt.tight_layout()
plt.show()


# How many clusters did DBSCAN identify? 3 clusters.

# How many observations were classified as noise? 0 observations.

# What does the label -1 mean? It indicates that a data point is classified as noise or an outlier.

# What happens if you increase eps from 0.25 to 0.5? The neighborhood radius expands, which typically merges clusters together and reduces noise points.

# What happens if you increase min_samples from 5 to 10? The density requirement becomes stricter, which can increase the number of noise points or cause small clusters to disappear.

# Why did we standardize the features? To ensure features with larger numerical ranges don't disproportionately dominate the Euclidean distance calculations.

# Why shouldn't every noise point automatically be considered fraudulent or problematic? Noise points can simply represent rare, legitimate behaviors, extreme values, or natural variability.

# What are two limitations of DBSCAN? It struggles with clusters of varying densities and high-dimensional data.
