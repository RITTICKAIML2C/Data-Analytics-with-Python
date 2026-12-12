# # What are the precision, recall, and F1 score at each threshold?
# Which threshold produces the highest recall?
# Which threshold produces the highest precision?
# What happens to false positives and false negatives when the threshold decreases?
# Why did we reduce the majority class only in the training set?
# Why is ROC-AUC useful when comparing models across different classification thresholds?

import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix,
    roc_auc_score
)

# ---------------------------------------
# 1. LOAD DATA
# ---------------------------------------

dataset = load_breast_cancer(as_frame=True)

X = dataset.data

# Original target:
# 0 = malignant
# 1 = benign
#
# Create a target where:
# 1 = malignant
# 0 = benign

y = (dataset.target == 0).astype(int)

print("Dataset shape:", X.shape)
print("\nClass distribution:")
print(y.value_counts())

# ---------------------------------------
# 2. TRAIN-TEST SPLIT
# ---------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ---------------------------------------
# 3. CREATE AN IMBALANCED TRAINING SET
# ---------------------------------------

train_data = X_train.copy()
train_data["target"] = y_train

majority = train_data[train_data["target"] == 0]
minority = train_data[train_data["target"] == 1]

# Keep all minority cases but only 40% of majority cases.
majority_reduced = majority.sample(
    frac=0.40,
    random_state=42
)

train_balanced = pd.concat(
    [majority_reduced, minority]
).sample(frac=1, random_state=42)

X_train_imb = train_balanced.drop(columns="target")
y_train_imb = train_balanced["target"]

print("\nTraining distribution after undersampling:")
print(y_train_imb.value_counts())

# ---------------------------------------
# 4. TRAIN LOGISTIC REGRESSION
# ---------------------------------------

model = make_pipeline(
    StandardScaler(),
    LogisticRegression(max_iter=2000, random_state=42)
)

model.fit(X_train_imb, y_train_imb)

# ---------------------------------------
# 5. GET PREDICTED PROBABILITIES
# ---------------------------------------

y_prob = model.predict_proba(X_test)[:, 1]

print("\nROC-AUC:", round(roc_auc_score(y_test, y_prob), 4))

# ---------------------------------------
# 6. COMPARE THRESHOLDS
# ---------------------------------------

thresholds = [0.30, 0.50, 0.70]

results = []

for threshold in thresholds:

    y_pred = (y_prob >= threshold).astype(int)

    results.append({
        "Threshold": threshold,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(
            y_test, y_pred, zero_division=0
        ),
        "Recall": recall_score(
            y_test, y_pred, zero_division=0
        ),
        "F1 Score": f1_score(
            y_test, y_pred, zero_division=0
        )
    })

    print(f"\nThreshold: {threshold}")
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred, labels=[0, 1]))

comparison = pd.DataFrame(results)

print("\nTHRESHOLD COMPARISON")
print(comparison.round(4).to_string(index=False))

# predictions; exact values depend on the output.
# 2. Highest Recall: Usually threshold 0.30, because a lower threshold identifies more positive cases.
# 3. Highest Precision: Usually threshold 0.70, because a higher threshold makes positive predictions more selective.
# 4. Effect of Decreasing Threshold: False positives generally increase, while false negatives generally decrease.
# 5. Undersampling Only Training Data: To reduce class imbalance while preventing data leakage and preserving the original test distribution.
# 6. Purpose of ROC-AUC: It measures a model's ability to distinguish between classes across all classification thresholds.
