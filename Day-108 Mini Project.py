# # Project requirements
# # 1. Explore the dataset and calculate the churn rate.
# # 2. Train a Random Forest using a stratified 75/25 split, random_state=42, n_estimators=100, and max_depth=4.
# # 3. Report accuracy, precision, recall, F1-score, ROC-AUC, and confusion matrix.
# # 4. Rank the three features by importance.
# # 5. Compare Random Forest with your Day 107 Decision Tree and Day 106 Logistic Regression results, using the same split.
# # 6. Write three business insights in this format: Finding → Evidence → Recommendation.
# # 7. Explain why this tiny dataset is insufficient to establish real-world model performance.
# # Bonus: Why might a Random Forest perform better than one Decision Tree, and why is it still possible for it to overfit?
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

# Use the DataFrame from your question above.

print("First five rows:")
print(df.head())

print("\nDataset shape:", df.shape)

print("\nMissing values:")
print(df.isnull().sum())

print("\nDuplicate rows:", df.duplicated().sum())

print("\nChurn counts:")
print(df["Churn"].value_counts().sort_index())

churn_rate = df["Churn"].mean() * 100
print(f"\nChurn rate: {churn_rate:.2f}%")

print("\nAverage feature values by churn status:")
print(
    df.groupby("Churn")[
        ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
    ].mean().round(2)
)


from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# Features and target
X = df[
    ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
]
y = df["Churn"]

# One shared stratified split for every model
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Decision Tree": DecisionTreeClassifier(
        max_depth=4,
        random_state=42
    ),
    "Random Forest": RandomForestClassifier(
        n_estimators=100,
        max_depth=4,
        random_state=42
    )
}

results = []
trained_models = {}

for name, model in models.items():
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    trained_models[name] = model

    results.append({
        "Model": name,
        "Accuracy": accuracy_score(y_test, y_pred),
        "Precision": precision_score(
            y_test, y_pred, zero_division=0
        ),
        "Recall": recall_score(
            y_test, y_pred, zero_division=0
        ),
        "F1-score": f1_score(
            y_test, y_pred, zero_division=0
        ),
        "ROC-AUC": roc_auc_score(y_test, y_prob)
    })

    print(f"\n{name}")
    print("Confusion matrix:")
    print(confusion_matrix(y_test, y_pred))

comparison_df = pd.DataFrame(results)

print("\nModel comparison:")
print(comparison_df.round(3).to_string(index=False))


rf_model = trained_models["Random Forest"]

importance_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance": rf_model.feature_importances_
})

importance_df = importance_df.sort_values(
    "Importance",
    ascending=False
).reset_index(drop=True)

importance_df.index = importance_df.index + 1
importance_df.index.name = "Rank"

print(importance_df)

