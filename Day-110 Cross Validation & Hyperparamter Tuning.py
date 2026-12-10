# # 1. What is Cross-Validation?
# Suppose you build a model to predict customer churn.
# You split your dataset into:
# - Training data: 80%
# - Testing data: 20%
# The problem? Your model's performance might depend heavily on which customers happen to land in the test set.
# Cross-validation helps you evaluate a model across multiple data splits.
# In 5-fold cross-validation:
# 1. Divide the dataset into 5 approximately equal parts.
# 2. Train on 4 parts and validate on the remaining part.
# 3. Repeat until every part has served as the validation set.
# 4. Calculate the average score across all 5 runs.

# # 2. What is Hyperparameter Tuning?
# A machine-learning model has settings that you choose before training. These are called hyperparameters.
# RandomForestClassifier(
#     n_estimators=100,
#     max_depth=5,
#     min_samples_leaf=2,
#     random_state=42
# )

# # 3. Grid Search vs. Randomized Search
# Grid Search: Tests every combination in a predefined parameter grid.
# Randomized Search: Samples a fixed number of combinations from the specified parameter distributions or lists.

# # 4. Why combine cross-validation with tuning?
# Suppose you test several models and choose the one with the highest score on a single validation set.
# You might accidentally select a model that performs unusually well on that particular split.
# Cross-validation evaluates each candidate across multiple folds, reducing dependence on one split.
