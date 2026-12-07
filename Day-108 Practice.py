# # Part A — Explore the data
# # 1. Display the first five rows and dataset shape.
# # 2. Check missing values and calculate the purchase rate.
# # 3. Compare the average visits and time on site by purchase status.
# # Part B — Train Random Forest
# # 1. Create X from Website_Visits and Time_On_Site; set y = Purchased.
# # 2. Use a 75/25 split with random_state=42 and stratify=y.
# # 3. Train a RandomForestClassifier with n_estimators=100, max_depth=4, and random_state=42.
# # 4. Calculate accuracy, precision, recall, F1-score, ROC-AUC, and confusion matrix.
# # Part C — Feature importance
# # 1. Display model.feature_importances_ in a sorted DataFrame.
# # 2. Identify the feature with the highest importance.
# # 3. Explain why feature importance does not prove causation.

import pandas as pd

df = pd.DataFrame({
    "Website_Visits": [
        1, 2, 1, 3, 2, 5, 6, 4, 7, 8,
        3, 6, 2, 7, 9, 4, 8, 5, 10, 6,
        1, 3, 9, 2, 7, 4, 10, 5, 8, 6
    ],
    "Time_On_Site": [
        2, 4, 3, 5, 4, 8, 9, 6, 10, 12,
        5, 8, 3, 10, 13, 6, 11, 7, 14, 9,
        1, 5, 12, 3, 9, 7, 15, 8, 11, 10
    ],
    "Purchased": [
        0, 0, 0, 0, 0, 1, 1, 0, 1, 1,
        0, 1, 0, 1, 1, 0, 1, 0, 1, 1,
        0, 0, 1, 0, 1, 0, 1, 1, 1, 1
    ]
})
print(df.head())
print("Shape:", df.shape)

# 2. Missing values and purchase rate
print(df.isnull().sum())
print("Purchase rate:", df["Purchased"].mean() * 100, "%")

# 3. Compare average behavior by purchase status
print(
    df.groupby("Purchased")[
        ["Website_Visits", "Time_On_Site"]
    ].mean()
)

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)

# 1. Separate features and target
X = df[["Website_Visits", "Time_On_Site"]]
y = df["Purchased"]

# 2. Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

# 3. Train the Random Forest model
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=4,
    random_state=42
)

model.fit(X_train, y_train)

# 4. Make predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# 5. Evaluate the model
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred))
print("Recall:", recall_score(y_test, y_pred))
print("F1-score:", f1_score(y_test, y_pred))
print("ROC-AUC:", roc_auc_score(y_test, y_prob))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))


# Create a feature importance DataFrame
importance_df = pd.DataFrame({
    "Feature": X.columns,
    "Importance": model.feature_importances_
})

# Sort from highest to lowest importance
importance_df = importance_df.sort_values(
    by="Importance",
    ascending=False
).reset_index(drop=True)

print(importance_df)

# Identify the most important feature
print("Highest importance feature:",
      importance_df.iloc[0]["Feature"])
