# # 1. What is DBSCAN?
# DBSCAN stands for Density-Based Spatial Clustering of Applications with Noise.
# Unlike K-Means, which groups observations around centroids, DBSCAN identifies clusters by finding areas where observations are densely packed.

# # 2. How does DBSCAN work?
# A noise point isn't necessarily fraudulent, incorrect, or a bad customer. It is simply not assigned to a dense cluster under the selected DBSCAN settings.

# # 3. Understanding the two main parameters
# Parameter 1: eps
# eps defines the neighborhood radius around each observation.
# - Too small: Many points may be labeled as noise.
# - Too large: Separate groups may merge into one cluster.
# Parameter 2: min_samples
# min_samples determines the minimum number of observations needed within an eps neighborhood for a point to qualify as a core point.
# - A smaller value can produce more clusters and classify fewer observations as noise.
# - A larger value generally requires denser neighborhoods and may classify more observations as noise

# # 4. Business takeaway
# DBSCAN can be particularly useful when you want to identify dense groups while separating unusual observations.
# However, it can struggle when clusters have very different densities. Its results also depend heavily on parameter selection.

