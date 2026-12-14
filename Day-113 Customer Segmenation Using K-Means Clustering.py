# # 1. What is Customer Segmentation?
# Customer segmentation groups customers with similar characteristics so businesses can develop more relevant strategies.

# # 2. What is K-Means Clustering?
# K-Means is an unsupervised machine-learning algorithm that groups observations into K clusters based on their similarity.

# # 3. How does K-Means work?
# K-Means follows four main steps:
# 1. Choose the number of clusters, K.
# 2. Initialize K cluster centers, called centroids.
# 3. Assign each customer to the nearest centroid.
# 4. Recalculate the centroids and repeat until the assignments stabilize or the stopping criterion is met.

# # 4. Why is feature scaling important?
# Suppose we cluster customers using:
# - Annual income: ₹300,000–₹2,000,000
# - Purchase frequency: 1–50 purchases

# # 5. How do we choose K?
# Two common methods are:
# Elbow Method
# Plot the within-cluster sum of squared distances, called inertia, for several K values.
# Look for a point where adding more clusters produces diminishing improvements.
# Silhouette Score
# Measures how well observations fit within their assigned clusters compared with neighboring clusters.
