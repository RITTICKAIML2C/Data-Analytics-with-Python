# # Business scenario: Explain customer churn predictions
# A subscription company wants to understand why its model flags customers as likely to churn.
# Use the same 30-customer dataset from previous lessons.
# Dataset features
# - Tenure_Months
# - Monthly_Charges
# - Support_Calls
# Target:
# - Churn: 1 = churned, 0 = retained
# Tasks
# A. Train a model
# - Split the data using train_test_split.
# - Train a Random Forest classifier.
# - Report accuracy, precision, recall, F1 score, and ROC-AUC.
# B. Calculate built-in feature importance
# - Rank all three features.
# - Identify the highest-ranked feature.
# C. Calculate permutation importance
# - Use the test set.
# - Use F1 as the scoring metric.
# - Perform 30 repeats for a more stable estimate than a single shuffle.
# - Report mean importance and standard deviation.
# D. Explain an individual prediction
# Choose one customer from the test set and report:
# - Actual churn status.
# - Predicted churn status.
# - Predicted churn probability.
# - The model's most important feature globally.
# Then explain why global feature importance alone cannot fully explain that individual prediction.
# E. Write three business recommendations
# For example:
# - Investigate early-tenure customer churn.
# - Review whether high monthly charges reflect poor perceived value.
# - Identify recurring support issues.
# Make clear that these are hypotheses to investigate, not proven causes.
# Bonus challenge ⭐
# Research SHAP and explain the difference between a global SHAP summary and a local SHAP explanation.

import pandas as pd

df = pd.DataFrame({
    "Tenure_Months": [
        1, 2, 3, 4, 5, 6, 8, 10, 12, 15,
        18, 20, 24, 30, 36, 2, 4, 7, 11, 14,
        19, 22, 27, 32, 40, 3, 9, 16, 25, 38
    ],
    "Monthly_Charges": [
        90, 85, 95, 80, 88, 75, 70, 65, 60, 55,
        58, 52, 50, 45, 40, 92, 86, 78, 68, 62,
        54, 51, 47, 43, 38, 89, 72, 57, 49, 41
    ],
    "Support_Calls": [
        5, 6, 4, 5, 4, 3, 3, 2, 2, 1,
        2, 1, 1, 0, 1, 6, 5, 4, 3, 2,
        2, 1, 1, 0, 0, 5, 3, 2, 1, 0
    ],
    "Churn": [
        1, 1, 1, 1, 1, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 1, 1, 1, 0, 0,
        0, 0, 0, 0, 0, 1, 0, 0, 0, 0
    ]
})

import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)
from sklearn.inspection import permutation_importance

# Load Dataset
df = pd.DataFrame({
    "Tenure_Months": [
        1, 2, 3, 4, 5, 6, 8, 10, 12, 15,
        18, 20, 24, 30, 36, 2, 4, 7, 11, 14,
        19, 22, 27, 32, 40, 3, 9, 16, 25, 38
    ],
    "Monthly_Charges": [
        90, 85, 95, 80, 88, 75, 70, 65, 60, 55,
        58, 52, 50, 45, 40, 92, 86, 78, 68, 62,
        54, 51, 47, 43, 38, 89, 72, 57, 49, 41
    ],
    "Support_Calls": [
        5, 6, 4, 5, 4, 3, 3, 2, 2, 1,
        2, 1, 1, 0, 1, 6, 5, 4, 3, 2,
        2, 1, 1, 0, 0, 5, 3, 2, 1, 0
    ],
    "Churn": [
        1, 1, 1, 1, 1, 0, 0, 0, 0, 0,
        0, 0, 0, 0, 0, 1, 1, 1, 0, 0,
        0, 0, 0, 0, 0, 1, 0, 0, 0, 0
    ]
})

X = df[["Tenure_Months", "Monthly_Charges", "Support_Calls"]]
y = df["Churn"]

# A. Train-Test Split & Model Training
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("--- A. MODEL PERFORMANCE ---")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, zero_division=0))
print("Recall:", recall_score(y_test, y_pred, zero_division=0))
print("F1 Score:", f1_score(y_test, y_pred, zero_division=0))
print("ROC-AUC:", roc_auc_score(y_test, y_prob))

# B. Built-in Feature Importance
builtin_imp = pd.Series(model.feature_importances_, index=X.columns).sort_values(ascending=False)
print("\n--- B. BUILT-IN FEATURE IMPORTANCE ---")
print(builtin_imp.round(4))
print("Highest-ranked feature:", builtin_imp.index[0])

# C. Permutation Importance
perm_result = permutation_importance(
    model, X_test, y_test, scoring="f1", n_repeats=30, random_state=42, n_jobs=-1
)
perm_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance_Mean": perm_result.importances_mean,
    "Importance_Std": perm_result.importances_std
}).sort_values("Importance_Mean", ascending=False)

print("\n--- C. PERMUTATION IMPORTANCE ---")
print(perm_df.round(4).to_string(index=False))

# D. Explain an Individual Prediction
print("\n--- D. INDIVIDUAL PREDICTION EXPLANATION ---")
sample_idx = 0
print(f"Customer Features:\n{X_test.iloc[sample_idx]}")
print(f"Actual Churn: {y_test.iloc[sample_idx]}")
print(f"Predicted Churn: {y_pred[sample_idx]}")
print(f"Predicted Churn Probability: {y_prob[sample_idx]:.4f}")
print(f"Global Most Important Feature: {builtin_imp.index[0]}")
