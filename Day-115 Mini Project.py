# Business scenario: Detecting unusual customer behavior
# A. Prepare the data
# - Inspect the dataset.
# - Select the three numerical features.
# - Exclude Customer_ID from the clustering inputs.
# - Standardize the features.
# B. Apply DBSCAN
# - Fit the model.
# - Add the cluster labels to the dataset.
# - Count the observations in each cluster.
# - Count the noise points.
# C. Experiment with parameters
# Compare these combinations:
# For each experiment, report:
# - Number of clusters, excluding noise
# - Number of noise points
# - Number of observations in each cluster
# Explain how changing the parameters affects the results.
# D. Business interpretation
# Answer these questions:
# 1. Which observations are classified as noise?
# 2. Why might those observations deserve further investigation?
# 3. What additional information would you need before deciding whether a customer is genuinely unusual?
# 4. Why is DBSCAN not, by itself, a fraud detection system?
# Important: A small synthetic dataset is useful for learning but is not sufficient to establish real customer behavior or detect actual fraud.
# E. Business recommendations
# Provide three recommendations explaining how the business could use DBSCAN results responsibly.
# Bonus challenge ⭐
# Compare DBSCAN with K-Means for this problem.
import pandas as pd
from sklearn.cluster import DBSCAN, KMeans
from sklearn.preprocessing import StandardScaler

# ---------------------------------------
# 0. LOAD DATASET
# ---------------------------------------

df = pd.DataFrame({
    "Customer_ID": range(1, 21),
    "Annual_Income": [
        25000, 28000, 30000, 32000, 35000,
        40000, 42000, 45000, 48000, 50000,
        55000, 58000, 60000, 65000, 70000,
        75000, 80000, 85000, 90000, 150000
    ],
    "Spending_Score": [
        20, 25, 18, 30, 28,
        45, 50, 48, 55, 52,
        70, 75, 72, 78, 80,
        35, 30, 25, 20, 95
    ],
    "Purchase_Frequency": [
        2, 3, 2, 4, 3,
        5, 6, 5, 7, 6,
        9, 10, 9, 11, 12,
        4, 3, 2, 2, 20
    ]
})

print("Dataset Preview:")
print(df.head())

# ---------------------------------------
# A. PREPARE THE DATA
# ---------------------------------------

# Select numerical features and exclude Customer_ID
feature_cols = ["Annual_Income", "Spending_Score", "Purchase_Frequency"]
X = df[feature_cols]

# Standardize the features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# ---------------------------------------
# B. APPLY DBSCAN (Base Model)
# ---------------------------------------

# Fit the model (using baseline parameters: eps=0.8, min_samples=3)
dbscan = DBSCAN(eps=0.8, min_samples=3)
cluster_labels = dbscan.fit_predict(X_scaled)

# Add cluster labels to the dataframe
df["DBSCAN_Cluster"] = cluster_labels

print("\n--- BASELINE DBSCAN RESULTS ---")
print("Cluster counts:\n", df["DBSCAN_Cluster"].value_counts().sort_index())

noise_count = (df["DBSCAN_Cluster"] == -1).sum()
num_clusters = len(set(cluster_labels) - {-1})
print(f"Number of clusters (excluding noise): {num_clusters}")
print(f"Number of noise points: {noise_count}")

# ---------------------------------------
# C. EXPERIMENT WITH PARAMETERS
# ---------------------------------------

print("\n--- PARAMETER EXPERIMENTS ---")

experiment_combinations = [
    {"eps": 0.5, "min_samples": 2},
    {"eps": 0.8, "min_samples": 3},
    {"eps": 1.2, "min_samples": 3}
]

for i, params in enumerate(experiment_combinations, 1):
    db_exp = DBSCAN(eps=params["eps"], min_samples=params["min_samples"])
    labels_exp = db_exp.fit_predict(X_scaled)
    
    n_clus = len(set(labels_exp) - {-1})
    n_noise = (labels_exp == -1).sum()
    counts = pd.Series(labels_exp).value_counts().sort_index().to_dict()
    
    print(f"\nExperiment {i} (eps={params['eps']}, min_samples={params['min_samples']}):")
    print(f"  - Clusters (excl. noise): {n_clus}")
    print(f"  - Noise points: {n_noise}")
    print(f"  - Observation counts per cluster/noise: {counts}")

# ---------------------------------------
# D. BUSINESS INTERPRETATION & RECOMMENDATIONS
# ---------------------------------------

print("1. Which observations are classified as noise?:")
print("   - Extreme outliers such as Customer 20 (very high income, spending, and purchase frequency) or isolated points that fail density thresholds.")
print("2. Why might those observations deserve further investigation?:")
print("   - They could represent VIP high-value clients, data entry errors, accounts compromised by fraud, or unique wholesale/commercial buyers.")
print("3. What additional information would you need before deciding if a customer is unusual?:")
print("   - Transaction metadata (device IDs, geolocation, IP addresses), customer account tenure, chargeback history, and communication logs.")
print("4. Why is DBSCAN not, by itself, a fraud detection system?:")
print("   - Unsupervised density clustering only highlights statistical anomalies based on distance metrics; it lacks domain rules, probabilistic scoring, and temporal context needed to confirm fraud.")

print("1. Use DBSCAN flags as a preliminary filter to route unusual profiles to manual compliance or tier-1 review queues rather than taking automated punitive action.")
print("2. Cross-reference cluster anomalies with secondary behavioral rules (e.g., sudden geographic shifts or rapid-fire transactions).")
print("3. Periodically retrain and recalibrate clustering parameters as normal customer behavior patterns evolve over time.")

# ---------------------------------------
# BONUS CHALLENGE: COMPARE DBSCAN WITH K-MEANS
# ---------------------------------------


# Apply K-Means with k=3
kmeans = KMeans(n_clusters=3, random_state=42, n_init=10)
df["KMeans_Cluster"] = kmeans.fit_predict(X_scaled)

print("K-Means Cluster Counts:\n", df["KMeans_Cluster"].value_counts().sort_index())
print("- K-Means forces every single observation into one of k clusters (no noise category), pulling extreme outliers like Customer 20 into the nearest cluster centroid.")
print("- DBSCAN identifies core dense groupings naturally and isolates anomalies as noise (-1), making it structurally superior for spotting atypical behavior or outliers.")

