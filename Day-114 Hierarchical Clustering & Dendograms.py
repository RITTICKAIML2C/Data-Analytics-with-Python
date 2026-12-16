# # 1. What is Hierarchical Clustering?
# Hierarchical clustering groups similar observations into a hierarchy of clusters.
# Unlike K-Means, which requires you to choose the number of clusters before fitting the model, hierarchical clustering can help you explore how clusters form at different levels.

# # 2. How does agglomerative clustering work?
# The algorithm follows these steps:
# 1. Initially, each observation is its own cluster.
# 2. Calculate distances between clusters.
# 3. Merge the two closest clusters according to the selected linkage method.
# 4. Recalculate cluster distances.
# 5. Repeat until all observations form one hierarchy.

# # 3. What is a dendrogram?
# A dendrogram is a tree-like diagram that shows how observations or clusters merge.
# - The leaves represent individual observations.
# - The branches represent cluster merges.
# - The height of each merge represents the distance at which clusters are joined.

