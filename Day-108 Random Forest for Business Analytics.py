# # 1. What is Random Forest?
# A Decision Tree makes a prediction using one tree. A Random Forest builds many trees and combines their predictions.

# # 2. Why use Random Forest?
# - Less overfitting risk: Usually more robust than a single unrestricted tree.
# - Captures nonlinear patterns: Learns complex relationships without requiring linearity.
# - Feature importance: Helps identify features useful for prediction.
# - No scaling usually required: Raw numerical features can generally be used directly.

# # 3. Build a Random Forest
# from sklearn.ensemble import RandomForestClassifier

# model = RandomForestClassifier(
#     n_estimators=100,
#     max_depth=4,
#     random_state=42
# )

# model.fit(X_train, y_train)

# y_pred = model.predict(X_test)
# y_prob = model.predict_proba(X_test)[:, 1]

