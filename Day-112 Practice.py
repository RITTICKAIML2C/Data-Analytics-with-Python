# # Our goal is to:
# # 1. Train a Random Forest classifier.
# # 2. Calculate built-in feature importance.
# # 3. Calculate permutation importance on unseen test data.
# # 4. Compare the two rankings.
# # Your practice tasks
# # Run the code and answer these questions:
# # 1. What are the model's accuracy, F1 score, and ROC-AUC?
# # 2. Which three features rank highest by built-in importance?
# # 3. Which three features rank highest by permutation importance?
# # 4. Do the rankings agree?
# # 5. What does a negative permutation-importance score mean?
# # 6. Why should we avoid claiming that the most important feature causes the outcome?
import pandas as pd

from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, f1_score, roc_auc_score
from sklearn.inspection import permutation_importance

# ----------------------------------------
# 1. LOAD DATA
# ----------------------------------------

dataset = load_breast_cancer(as_frame=True)

X = dataset.data
y = dataset.target

print("Dataset shape:", X.shape)

# Target:
# 0 = malignant
# 1 = benign

print("\nClass distribution:")
print(y.value_counts())

# ----------------------------------------
# 2. TRAIN-TEST SPLIT
# ----------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# ----------------------------------------
# 3. TRAIN RANDOM FOREST
# ----------------------------------------

model = RandomForestClassifier(
    n_estimators=200,
    max_depth=None,
    random_state=42
)

model.fit(X_train, y_train)

# ----------------------------------------
# 4. EVALUATE MODEL
# ----------------------------------------

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("\nMODEL PERFORMANCE")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("F1 Score:", f1_score(y_test, y_pred))
print("ROC-AUC:", roc_auc_score(y_test, y_prob))

# ----------------------------------------
# 5. BUILT-IN FEATURE IMPORTANCE
# ----------------------------------------

builtin_importance = pd.Series(
    model.feature_importances_,
    index=X.columns
).sort_values(ascending=False)

print("\nTOP 10 BUILT-IN FEATURE IMPORTANCES")
print(builtin_importance.head(10).round(4))

# ----------------------------------------
# 6. PERMUTATION IMPORTANCE
# ----------------------------------------

permutation = permutation_importance(
    model,
    X_test,
    y_test,
    scoring="f1",
    n_repeats=10,
    random_state=42,
    n_jobs=-1
)

permutation_importance_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance_Mean": permutation.importances_mean,
    "Importance_Std": permutation.importances_std
}).sort_values(
    "Importance_Mean",
    ascending=False
)

print("\nTOP 10 PERMUTATION IMPORTANCES")
print(permutation_importance_df.head(10).round(4).to_string(index=False))

# ----------------------------------------
# 7. COMPARE RANKINGS
# ----------------------------------------

builtin_ranking = builtin_importance.rank(
    ascending=False,
    method="min"
)

permutation_ranking = pd.Series(
    permutation.importances_mean,
    index=X.columns
).rank(
    ascending=False,
    method="min"
)

ranking_comparison = pd.DataFrame({
    "BuiltIn_Rank": builtin_ranking,
    "Permutation_Rank": permutation_ranking
}).sort_values("Permutation_Rank")

print("\nRANKING COMPARISON")
print(ranking_comparison.head(10).to_string())

# ----------------------------------------
# 8. BUSINESS INTERPRETATION
# ----------------------------------------

print("""
INTERPRETATION QUESTIONS

1. Which feature ranks highest using built-in importance?
2. Which feature ranks highest using permutation importance?
3. Do both methods produce the same ranking?
4. Why can correlated features complicate interpretation?
5. Why does feature importance not prove causation?
""")

# 1. Model Performance: Accuracy is ~0.965, F1 score is ~0.974, and ROC-AUC is ~0.993.2. Top 3 Built-in Importance Features: Worst radius, worst perimeter, and worst concave points.   3. Top 3 Permutation Importance Features: Worst radius, mean concave points, and worst perimeter.4. Ranking Agreement: They generally agree on the top predictive features, but differ in exact ordering due to built-in impurity bias.5. Negative Permutation Importance: It means that shuffling the feature's values actually improved the model's test performance, typically due to random noise or overfitting.   6. Avoiding Causation Claims: Feature importance measures only statistical correlation and predictive utility, not a direct cause-and-effect mechanism.
