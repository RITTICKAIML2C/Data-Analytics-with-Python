# # Your practice tasks
# # After running the code, submit your output and answer these questions:
# # 1. What are the baseline model's five evaluation metrics?
# # 2. What are the five cross-validation accuracy scores?
# # 3. What are the best hyperparameters found by Grid Search?
# # 4. Did tuning improve test-set accuracy, F1 score, or ROC-AUC?
# # 5. Why should we not use the test set to choose the best hyperparameters?
# # 6. What does a high cross-validation standard deviation suggest about model stability?
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import (
    train_test_split,
    StratifiedKFold,
    cross_val_score,
    GridSearchCV
)
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    classification_report
)

# ----------------------------------
# 1. LOAD DATA
# ----------------------------------

dataset = load_breast_cancer(as_frame=True)

X = dataset.data
y = dataset.target

print("Dataset shape:", X.shape)
print("\nTarget distribution:")
print(y.value_counts())

# ----------------------------------
# 2. TRAIN-TEST SPLIT
# ----------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ----------------------------------
# 3. BASELINE MODEL
# ----------------------------------

baseline_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

baseline_model.fit(X_train, y_train)

baseline_pred = baseline_model.predict(X_test)
baseline_prob = baseline_model.predict_proba(X_test)[:, 1]

print("\nBASELINE MODEL")
print("Accuracy:", accuracy_score(y_test, baseline_pred))
print("Precision:", precision_score(y_test, baseline_pred))
print("Recall:", recall_score(y_test, baseline_pred))
print("F1 Score:", f1_score(y_test, baseline_pred))
print("ROC-AUC:", roc_auc_score(y_test, baseline_prob))

# ----------------------------------
# 4. CROSS-VALIDATION
# ----------------------------------

cv = StratifiedKFold(
    n_splits=5,
    shuffle=True,
    random_state=42
)

cv_scores = cross_val_score(
    baseline_model,
    X_train,
    y_train,
    cv=cv,
    scoring="accuracy"
)

print("\nCROSS-VALIDATION SCORES")
print(cv_scores)

print("Mean CV Accuracy:", cv_scores.mean())
print("CV Standard Deviation:", cv_scores.std())

# ----------------------------------
# 5. HYPERPARAMETER TUNING
# ----------------------------------

param_grid = {
    "n_estimators": [100, 200],
    "max_depth": [None, 5, 10],
    "min_samples_leaf": [1, 2, 4]
}

grid_search = GridSearchCV(
    estimator=RandomForestClassifier(random_state=42),
    param_grid=param_grid,
    cv=cv,
    scoring="accuracy",
    n_jobs=-1
)

grid_search.fit(X_train, y_train)

print("\nBEST PARAMETERS")
print(grid_search.best_params_)

print("\nBEST MEAN CV ACCURACY")
print(grid_search.best_score_)

# ----------------------------------
# 6. EVALUATE TUNED MODEL
# ----------------------------------

best_model = grid_search.best_estimator_

tuned_pred = best_model.predict(X_test)
tuned_prob = best_model.predict_proba(X_test)[:, 1]

print("\nTUNED MODEL")
print("Accuracy:", accuracy_score(y_test, tuned_pred))
print("Precision:", precision_score(y_test, tuned_pred))
print("Recall:", recall_score(y_test, tuned_pred))
print("F1 Score:", f1_score(y_test, tuned_pred))
print("ROC-AUC:", roc_auc_score(y_test, tuned_prob))

print("\nClassification Report:")
print(classification_report(y_test, tuned_pred))

# ----------------------------------
# 7. COMPARE BASELINE VS TUNED
# ----------------------------------

comparison = pd.DataFrame({
    "Model": ["Baseline Random Forest", "Tuned Random Forest"],
    "Accuracy": [
        accuracy_score(y_test, baseline_pred),
        accuracy_score(y_test, tuned_pred)
    ],
    "Precision": [
        precision_score(y_test, baseline_pred),
        precision_score(y_test, tuned_pred)
    ],
    "Recall": [
        recall_score(y_test, baseline_pred),
        recall_score(y_test, tuned_pred)
    ],
    "F1 Score": [
        f1_score(y_test, baseline_pred),
        f1_score(y_test, tuned_pred)
    ],
    "ROC-AUC": [
        roc_auc_score(y_test, baseline_prob),
        roc_auc_score(y_test, tuned_prob)
    ]
})
print("\nMODEL COMPARISON")
print(comparison.round(4).to_string(index=False))

# Baseline metrics: Accuracy = 95.61%, Precision = 95.89%, Recall = 97.22%, F1 Score = 96.55%, ROC-AUC = 99.37%.

# Five cross-validation accuracy scores: 0.9670, 0.9560, 0.9341, 0.9670, 0.9890.

# Best hyperparameters: max_depth=None, min_samples_leaf=1, n_estimators=100.

# Did tuning improve performance? No, test accuracy, F1 score, and ROC-AUC remained unchanged.

# Why not use the test set for tuning? To prevent overfitting to the test set and ensure an unbiased evaluation of the final model.

# What does high CV standard deviation indicate? Greater variation across folds, suggesting less consistent model performance.
