# # 1. Why one train/test split isn't always enough
# Suppose you train a forecasting model on January–June and test it on July. Your model's performance may depend heavily on what happened in July.
# Instead of relying on just one split, time-series cross-validation evaluates forecasts over multiple chronological splits.
# Never randomly shuffle time-series observations: doing so can leak future information into the training data.

# # 2. Three important approaches
# A. Expanding window
# The training dataset grows with each split.
# - Fold 1: train days 1–100, test days 101–110
# - Fold 2: train days 1–110, test days 111–120
# - Fold 3: train days 1–120, test days 121–130

# B. Sliding window
# The training window maintains a fixed size and moves forward.
# - Fold 1: train days 1–100, test days 101–110
# - Fold 2: train days 11–110, test days 111–120
# - Fold 3: train days 21–120, test days 121–130
# Useful when recent data matters more than older history.

# C. Walk-forward validation
# Train on the past, predict the next period, evaluate, and then advance through time.
# This closely mimics real forecasting operations. Depending on the design, you can update the model at every step or after each batch.
