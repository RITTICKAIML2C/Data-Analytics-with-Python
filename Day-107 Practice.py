# # Part A — Explore
# # 1. Display the first five rows, shape, and missing values.
# # 2. Calculate the purchase rate.
# # 3. Compare average website visits and time on site for purchasers and non-purchasers.
# # Part B — Train the model
# # 1. Split data into 75% training and 25% testing.
# # 2. Use random_state=42 and stratify=y.
# # 3. Train a DecisionTreeClassifier with max_depth=3.
# # 4. Calculate accuracy, precision, recall, F1-score, ROC-AUC, and confusion matrix.
# # Part C — Control overfitting
# # Train a second tree with max_depth=None. Compare its training and test accuracy against the depth-3 model. Explain which model appears to generalize better, while noting the limitations of the small test set
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import (accuracy_score, precision_score, recall_score, f1_score, roc_auc_score, confusion_matrix)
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
# Create DataFrame using your given dataset
df = pd.DataFrame({
    "Website_Visits": [1,2,1,3,2,5,6,4,7,8,3,6,2,7,9,4,8,5,10,6,1,3,9,2,7,4,10,5,8,6],
    "Time_On_Site": [2,4,3,5,4,8,9,6,10,12,5,8,3,10,13,6,11,7,14,9,1,5,12,3,9,7,15,8,11,10],
    "Purchased": [0,0,0,0,0,1,1,0,1,1,0,1,0,1,1,0,1,0,1,1,0,0,1,0,1,0,1,1,1,1]
})

# Part A: Explore
print(df.head())
print("Shape:", df.shape)
print(df.isnull().sum())
print("Purchase rate:", df["Purchased"].mean())

print(df.groupby("Purchased")[["Website_Visits", "Time_On_Site"]].mean())

# Part B: Split data and train depth-3 tree
X = df[["Website_Visits", "Time_On_Site"]]
y = df["Purchased"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

model = DecisionTreeClassifier(max_depth=3, random_state=42)
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

print("\nDepth-3 Model")
print("Accuracy:", accuracy_score(y_test, y_pred))
print("Precision:", precision_score(y_test, y_pred, zero_division=0))
print("Recall:", recall_score(y_test, y_pred, zero_division=0))
print("F1-score:", f1_score(y_test, y_pred, zero_division=0))
print("ROC-AUC:", roc_auc_score(y_test, y_prob))
print("Confusion Matrix:\n", confusion_matrix(y_test, y_pred))

# Part C: Compare overfitting
deep_model = DecisionTreeClassifier(max_depth=None, random_state=42)
deep_model.fit(X_train, y_train)

print("\nTraining Accuracy")
print("Depth-3:", accuracy_score(y_train, model.predict(X_train)))
print("Unlimited:", accuracy_score(y_train, deep_model.predict(X_train)))

print("\nTesting Accuracy")
print("Depth-3:", accuracy_score(y_test, model.predict(X_test)))
print("Unlimited:", accuracy_score(y_test, deep_model.predict(X_test)))
