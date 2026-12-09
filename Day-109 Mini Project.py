# # 1. Train a GradientBoostingClassifier.
# # 2. Evaluate accuracy, precision, recall, F1 score, ROC-AUC, and the confusion matrix.
# # 3. Compare Logistic Regression, Decision Tree, Random Forest, and Gradient Boosting using the same train-test split.
# # 4. Rank the features by importance.
# # 5. Write three business recommendations based on the results.
# # 6. Explain one limitation of using a dataset with only 30 customers.
# # Bonus: Explain why Gradient Boosting can perform well but may overfit if its parameters are poorly chosen.

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier, GradientBoostingClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# --------------------------------------------------
# 1. CREATE DATASET
# --------------------------------------------------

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

print("Dataset shape:", df.shape)
print("\nChurn distribution:")
print(df["Churn"].value_counts())


# --------------------------------------------------
# 2. SEPARATE FEATURES AND TARGET
# --------------------------------------------------

X = df[[
    "Tenure_Months",
    "Monthly_Charges",
    "Support_Calls"
]]

y = df["Churn"]


# --------------------------------------------------
# 3. TRAIN-TEST SPLIT
# --------------------------------------------------

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# --------------------------------------------------
# 4. DEFINE FOUR CLASSIFICATION MODELS
# --------------------------------------------------

models = {
    "Logistic Regression": make_pipeline(
        StandardScaler(),
        LogisticRegression(max_iter=1000)
    ),

    "Decision Tree": DecisionTreeClassifier(
        random_state=42,
        max_depth=3
    ),

    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ),

    "Gradient Boosting": GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=0.1,
        max_depth=2,
        random_state=42
    )
}


# --------------------------------------------------
# 5. TRAIN AND EVALUATE ALL MODELS
# --------------------------------------------------

results = []
trained_models = {}

for name, model in models.items():

    # Train model
    model.fit(X_train, y_train)

    # Save trained model
    trained_models[name] = model

    # Predictions
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    # Evaluation metrics
    accuracy = accuracy_score(y_test, y_pred)

    precision = precision_score(
        y_test, y_pred, zero_division=0
    )

    recall = recall_score(
        y_test, y_pred, zero_division=0
    )

    f1 = f1_score(
        y_test, y_pred, zero_division=0
    )

    roc_auc = roc_auc_score(y_test, y_prob)

    # Confusion matrix: [[TN, FP], [FN, TP]]
    cm = confusion_matrix(
        y_test, y_pred, labels=[0, 1]
    )

    results.append({
        "Model": name,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1,
        "ROC-AUC": roc_auc
    })

    print("\n" + "=" * 50)
    print(name)
    print("=" * 50)

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")
    print(f"ROC-AUC:   {roc_auc:.4f}")

    print("\nConfusion Matrix:")
    print(cm)

    print("\nTN:", cm[0, 0])
    print("FP:", cm[0, 1])
    print("FN:", cm[1, 0])
    print("TP:", cm[1, 1])


# --------------------------------------------------
# 6. COMPARE THE FOUR MODELS
# --------------------------------------------------

comparison = pd.DataFrame(results)

comparison = comparison.sort_values(
    by=["F1 Score", "ROC-AUC", "Accuracy"],
    ascending=False
)

print("\n\nMODEL COMPARISON")
print(comparison.round(4).to_string(index=False))


# --------------------------------------------------
# 7. RANK FEATURES BY IMPORTANCE
# --------------------------------------------------

# Tree-based models have native feature importances.
for model_name in [
    "Decision Tree",
    "Random Forest",
    "Gradient Boosting"
]:

    model = trained_models[model_name]

    importance = pd.Series(
        model.feature_importances_,
        index=X.columns
    ).sort_values(ascending=False)

    print("\n" + "=" * 50)
    print(f"Feature Importance: {model_name}")
    print("=" * 50)

    print(importance.round(4))

    print("Most important feature:", importance.idxmax())


# Logistic Regression uses coefficients, not native
# tree feature importance. Compare absolute standardized
# coefficients for a rough importance ranking.
lr = trained_models["Logistic Regression"]
lr_coefficients = lr.named_steps["logisticregression"].coef_[0]

lr_importance = pd.Series(
    abs(lr_coefficients),
    index=X.columns
).sort_values(ascending=False)

print("\nLogistic Regression: Absolute Coefficient Ranking")
print(lr_importance.round(4))


# --------------------------------------------------
# 8. THREE BUSINESS RECOMMENDATIONS
# --------------------------------------------------

print("\n\nBUSINESS RECOMMENDATIONS")

print("""
1. Customer retention:
   Identify customers with short tenure and high predicted
   churn risk. Test onboarding support and early-retention
   offers for these customers.

2. Pricing review:
   Investigate whether customers paying higher monthly
   charges are more likely to leave. Test suitable plans
   or targeted discounts before changing prices broadly.

3. Improve customer support:
   Monitor customers with repeated support calls.
   Resolve recurring problems quickly and measure whether
   follow-up support reduces actual churn.
""")


# --------------------------------------------------
# 9. LIMITATION OF THE DATASET
# --------------------------------------------------

print("\nDATASET LIMITATION")

print("""
The dataset contains only 30 customers, including just
8 churn cases. The test set contains only 8 customers.
Consequently, a single incorrect prediction can noticeably
change the evaluation metrics. The results may not
generalize to a larger real-world customer population.
""")


# --------------------------------------------------
# 10. WHY GRADIENT BOOSTING CAN OVERFIT
# --------------------------------------------------

print("\nGRADIENT BOOSTING: OVERFITTING")

print("""
Gradient Boosting builds trees sequentially, with each new
tree attempting to correct errors made by earlier trees.

It can perform well by learning complex patterns.
However, too many trees, overly deep trees, or a learning
rate that is too high can make the model fit noise in the
training data.

To reduce overfitting:
- Limit tree depth.
- Tune the number of estimators.
- Try a smaller learning rate.
- Use cross-validation to select parameters.
- Evaluate on data not used during training.
""")
