# # Business scenario: Predicting customer churn
# # A. Prepare the data
# # - Separate the features and target.
# # - Create a stratified training and test split.
# # - Keep the test set untouched during tuning.
# # B. Establish a baseline
# # - Train a Random Forest model.
# # - Calculate accuracy, precision, recall, F1 score, and ROC-AUC.
# # C. Apply cross-validation
# # - Use StratifiedKFold with 5 folds if the training data supports it.
# # - Calculate mean and standard deviation of the F1 scores.
# # - If any fold has too few examples of a class, reduce the number of folds and explain why.
# # D. Tune the model
# # E. Evaluate and interpret
# # - Compare baseline and tuned models.
# # - Report all five metrics.
# # - Explain which errors would be most costly to the business: false positives or false negatives.
# # - Recommend one next step before deploying the model.
# # Bonus: Explain why a perfect cross-validation score on a dataset of only 30 customers would not necessarily mean the model generalizes well.

import numpy as np
from sklearn.model_selection import (
    train_test_split, StratifiedKFold,
    cross_val_score, GridSearchCV
)
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score, precision_score, recall_score,
    f1_score, roc_auc_score, confusion_matrix
)

# A. Prepare data
X = np.array([
    [1,90,5], [2,85,6], [3,95,4], [4,80,5], [5,88,4],
    [6,75,3], [8,70,3], [10,65,2], [12,60,2], [15,55,1],
    [18,58,2], [20,52,1], [24,50,1], [30,45,0], [36,40,1],
    [2,92,6], [4,86,5], [7,78,4], [11,68,3], [14,62,2],
    [19,54,2], [22,51,1], [27,47,1], [32,43,0], [40,38,0],
    [3,89,5], [9,72,3], [16,57,2], [25,49,1], [38,41,0]
])

y = np.array([
    1,1,1,1,1,0,0,0,0,0,0,0,0,0,0,
    1,1,1,0,0,0,0,0,0,0,1,0,0,0,0
])

# Columns: Tenure_Months, Monthly_Charges, Support_Calls
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

def evaluate(model, X_test, y_test):
    predictions = model.predict(X_test)
    probabilities = model.predict_proba(X_test)[:, 1]

    return {
        "Accuracy": accuracy_score(y_test, predictions),
        "Precision": precision_score(y_test, predictions, zero_division=0),
        "Recall": recall_score(y_test, predictions, zero_division=0),
        "F1": f1_score(y_test, predictions, zero_division=0),
        "ROC-AUC": roc_auc_score(y_test, probabilities)
    }

# B. Baseline model
baseline = RandomForestClassifier(random_state=42)
baseline.fit(X_train, y_train)

print("Baseline:", evaluate(baseline, X_test, y_test))

# C. Five-fold stratified cross-validation
skf = StratifiedKFold(
    n_splits=5, shuffle=True, random_state=42
)

cv_scores = cross_val_score(
    RandomForestClassifier(random_state=42),
    X_train, y_train, cv=skf, scoring="f1"
)

print("CV F1 scores:", cv_scores)
print("Mean CV F1:", cv_scores.mean())
print("CV F1 standard deviation:", cv_scores.std())

# D. Hyperparameter tuning
param_grid = {
    "n_estimators": [50, 100],
    "max_depth": [2, 3, None],
    "min_samples_leaf": [1, 2, 3]
}

grid = GridSearchCV(
    estimator=RandomForestClassifier(random_state=42),
    param_grid=param_grid,
    scoring="f1",
    cv=3
)

grid.fit(X_train, y_train)

print("Best parameters:", grid.best_params_)
print("Best CV F1:", grid.best_score_)

# E. Final comparison on the untouched test set
tuned = grid.best_estimator_

print("Tuned:", evaluate(tuned, X_test, y_test))
print("Tuned confusion matrix:")
print(confusion_matrix(y_test, tuned.predict(X_test)))
