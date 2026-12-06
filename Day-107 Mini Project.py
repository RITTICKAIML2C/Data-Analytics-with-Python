# # Part 3 — Mini Project: Customer Churn Prediction
# # Reuse the 30-customer churn dataset from Day 106 with these features:
# # - Tenure_Months
# # - Monthly_Charges
# # - Support_Calls
# # Target: Churn (1 = churned, 0 = retained).
# # Project requirements
# # 1. Explore the data and calculate the churn rate.
# # 2. Train a depth-3 Decision Tree using a stratified 75/25 split and random_state=42.
# # 3. Report accuracy, precision, recall, F1-score, ROC-AUC, and the confusion matrix.
# # 4. Display the tree using plot_tree() and explain at least two decision rules.
# # 5. Compare the Decision Tree's test results with your Day 106 Logistic Regression results.
# # 6. Give three business recommendations supported by the dataset, and explain one limitation.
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
import matplotlib.pyplot as plt
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import (accuracy_score, precision_score, recall_score,
                             f1_score, roc_auc_score, confusion_matrix,
                             classification_report)

# Use your given 30-customer DataFrame: df

# Part 1: Explore
print(df.head())
print("Shape:", df.shape)
print("Missing values:\n", df.isnull().sum())
print("Churn rate:", df["Churn"].mean())

print(df.groupby("Churn")[
    ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
].mean())

# Part 2: Train model
X = df[["Tenure_Months", "Monthly_Charges", "Support_Calls"]]
y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

pred = model.predict(X_test)
prob = model.predict_proba(X_test)[:, 1]

print("\nDecision Tree Metrics")
print("Accuracy:", accuracy_score(y_test, pred))
print("Precision:", precision_score(y_test, pred, zero_division=0))
print("Recall:", recall_score(y_test, pred, zero_division=0))
print("F1-score:", f1_score(y_test, pred, zero_division=0))
print("ROC-AUC:", roc_auc_score(y_test, prob))
print("Confusion Matrix:\n", confusion_matrix(y_test, pred))

# Part 3: Visualize tree
plt.figure(figsize=(16, 8))
plot_tree(model, feature_names=X.columns,
          class_names=["Retained", "Churned"],
          filled=True, rounded=True)
plt.show()

# Part 4: Decision rules
print("\nTree rules:")
print(__import__("sklearn").tree.export_text(
    model, feature_names=list(X.columns)
))

# Part 5: Compare with Day 106 Logistic Regression
# Enter the actual Day 106 test metrics below.
logistic_results = {
    "Accuracy": None,
    "Precision": None,
    "Recall": None,
    "F1-score": None,
    "ROC-AUC": None
}

tree_results = {
    "Accuracy": accuracy_score(y_test, pred),
    "Precision": precision_score(y_test, pred, zero_division=0),
    "Recall": recall_score(y_test, pred, zero_division=0),
    "F1-score": f1_score(y_test, pred, zero_division=0),
    "ROC-AUC": roc_auc_score(y_test, prob)
}

print("\nTree:", tree_results)
print("Logistic Regression:", logistic_results)
