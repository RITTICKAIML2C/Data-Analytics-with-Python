# # Business scenario: Customer churn intervention
# # Dataset : Use the 30-customer churn dataset from previous lessons.
# Features:
# - Tenure_Months
# - Monthly_Charges
# - Support_Calls
# A. Explore the data
# - Calculate the churn rate.
# - Identify the class imbalance.
# - Compare average tenure, monthly charges, and support calls between the two classes.
# B. Build a baseline model
# - Use Logistic Regression.
# - Create a stratified train-test split.
# - Apply feature scaling through a pipeline.
# - Calculate accuracy, precision, recall, F1 score, and ROC-AUC.
# C. Compare thresholds
# Test these thresholds:
# thresholds = [0.25, 0.35, 0.50, 0.65, 0.75]
# For each threshold, calculate:
# - Accuracy
# - Precision
# - Recall
# - F1 score
# - Confusion matrix
# D. Make a business decision
# Assume the company wants to catch at least 80% of customers who will churn, while avoiding excessive retention spending.
# - Which threshold would you choose?
# - Does any threshold achieve at least 80% recall?
# - How many false positives occur at your selected threshold?
# - What would you recommend to the retention team?
# Do not assume a threshold meets the recall target without checking the actual results.
# E. Explain limitations
# Describe why a dataset containing only 30 customers is insufficient for confidently deploying a churn-prediction model.
# Bonus challenge ⭐
# Explain the difference between:
# - Random undersampling
# - Random oversampling
# - SMOTE
# - Class weighting
# For an extra challenge, investigate class_weight="balanced" in Logistic Regression and compare its results against your baseline.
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
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# ---------------------------------------
# 1. CREATE DATASET
# ---------------------------------------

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

X = df.drop(columns="Churn")
y = df["Churn"]

# ---------------------------------------
# A. EXPLORE THE DATA
# ---------------------------------------

print("DATASET OVERVIEW")
print(df.head())
print("\nDataset shape:", df.shape)

print("\nClass distribution:")
print(y.value_counts().sort_index())

print("\nChurn rate:", round(y.mean() * 100, 2), "%")

print("\nClass proportions:")
print((y.value_counts(normalize=True) * 100).round(2))

print("\nFeature averages by churn class:")
print(df.groupby("Churn")[[
    "Tenure_Months",
    "Monthly_Charges",
    "Support_Calls"
]].mean().round(2))

# ---------------------------------------
# B. STRATIFIED TRAIN-TEST SPLIT
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nTraining class distribution:")
print(y_train.value_counts().sort_index())

print("\nTesting class distribution:")
print(y_test.value_counts().sort_index())

# ---------------------------------------
# C. BASELINE LOGISTIC REGRESSION
# ---------------------------------------

baseline_model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=2000, random_state=42)
)

baseline_model.fit(X_train, y_train)

y_prob = baseline_model.predict_proba(X_test)[:, 1]
y_pred = (y_prob >= 0.50).astype(int)

print("\nBASELINE MODEL - THRESHOLD 0.50")
print("Accuracy:", round(accuracy_score(y_test, y_pred), 4))
print("Precision:", round(precision_score(
    y_test, y_pred, zero_division=0
), 4))
print("Recall:", round(recall_score(
    y_test, y_pred, zero_division=0
), 4))
print("F1 Score:", round(f1_score(
    y_test, y_pred, zero_division=0
), 4))
print("ROC-AUC:", round(roc_auc_score(y_test, y_prob), 4))
print("Confusion Matrix:\n", confusion_matrix(
    y_test, y_pred, labels=[0, 1]
))

# ---------------------------------------
# D. THRESHOLD COMPARISON
# ---------------------------------------

thresholds = [0.25, 0.35, 0.50, 0.65, 0.75]

results = []

for threshold in thresholds:
    y_threshold_pred = (y_prob >= threshold).astype(int)

    cm = confusion_matrix(
        y_test, y_threshold_pred, labels=[0, 1]
    )

    tn, fp, fn, tp = cm.ravel()

    results.append({
        "Threshold": threshold,
        "Accuracy": accuracy_score(y_test, y_threshold_pred),
        "Precision": precision_score(
            y_test, y_threshold_pred, zero_division=0
        ),
        "Recall": recall_score(
            y_test, y_threshold_pred, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, y_threshold_pred, zero_division=0
        ),
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "TP": tp
    })

    print(f"\nThreshold: {threshold}")
    print("Confusion Matrix:\n", cm)

comparison = pd.DataFrame(results)

print("\nTHRESHOLD COMPARISON")
print(comparison.round(4).to_string(index=False))

# ---------------------------------------
# E. BUSINESS DECISION
# ---------------------------------------

target_recall = 0.80

eligible = comparison[
    comparison["Recall"] >= target_recall
]

print("\nBUSINESS DECISION")

if eligible.empty:
    print("No tested threshold achieves 80% recall.")
else:
    # Select the highest threshold meeting the recall target.
    selected = eligible.sort_values(
        "Threshold", ascending=False
    ).iloc[0]

    print("Selected threshold:", selected["Threshold"])
    print("Recall:", round(selected["Recall"], 4))
    print("Precision:", round(selected["Precision"], 4))
    print("False positives:", int(selected["FP"]))
    print("False negatives:", int(selected["FN"]))

print("\nRecommendation:")
print(
    "Use the selected threshold as an initial experiment. "
    "Validate it on a larger dataset and monitor retention costs "
    "before deploying it."
)

# ---------------------------------------
# BONUS: CLASS_WEIGHT="BALANCED"
# ---------------------------------------

weighted_model = make_pipeline(
    StandardScaler(),
    LogisticRegression(
        max_iter=2000,
        random_state=42,
        class_weight="balanced"
    )
)

weighted_model.fit(X_train, y_train)

weighted_prob = weighted_model.predict_proba(X_test)[:, 1]
weighted_pred = (weighted_prob >= 0.50).astype(int)

print("\nCLASS-WEIGHTED MODEL - THRESHOLD 0.50")
print("Accuracy:", round(accuracy_score(
    y_test, weighted_pred
), 4))
print("Precision:", round(precision_score(
    y_test, weighted_pred, zero_division=0
), 4))
print("Recall:", round(recall_score(
    y_test, weighted_pred, zero_division=0
), 4))
print("F1 Score:", round(f1_score(
    y_test, weighted_pred, zero_division=0
), 4))
print("ROC-AUC:", round(roc_auc_score(
    y_test, weighted_prob
), 4))
print("Confusion Matrix:\n", confusion_matrix(
    y_test, weighted_pred, labels=[0, 1]
))

# Compare baseline and class-weighted models across thresholds
weighted_results = []

for threshold in thresholds:
    pred = (weighted_prob >= threshold).astype(int)
    tn, fp, fn, tp = confusion_matrix(
        y_test, pred, labels=[0, 1]
    ).ravel()

    weighted_results.append({
        "Threshold": threshold,
        "Accuracy": accuracy_score(y_test, pred),
        "Precision": precision_score(
            y_test, pred, zero_division=0
        ),
        "Recall": recall_score(
            y_test, pred, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, pred, zero_division=0
        ),
        "TN": tn,
        "FP": fp,
        "FN": fn,
        "TP": tp
    })

print("\nCLASS-WEIGHTED THRESHOLD COMPARISON")
print(pd.DataFrame(weighted_results).round(4).to_string(index=False))
