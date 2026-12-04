# # Part A — Explore the data
# # 1. Display the first five rows and dataset shape.
# # 2. Check for missing values.
# # 3. Calculate the purchase rate.
# # 4. Compare average website visits and time on site for purchasers versus non-purchasers.
# # Part B — Build the model
# # Calculate:
# # - Accuracy, precision, recall, and F1-score.
# # - ROC-AUC using y_prob.
# # - Confusion matrix.
# # Part C — Interpret the model
# # 1. Which feature has the larger positive or negative coefficient?
# # 2. What does a positive coefficient mean?
# # 3. Why shouldn't you assume a feature causes purchases simply because its coefficient is positive?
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
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

X = df[["Website_Visits", "Time_On_Site"]]
y = df["Purchased"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

model = LogisticRegression()
model.fit(X_train, y_train)

y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix,
    classification_report
)

# ==========================================
# DATASET
# ==========================================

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


# ==========================================
# PART A — EXPLORE THE DATA
# ==========================================

print("=" * 50)
print("PART A — DATA EXPLORATION")
print("=" * 50)

# 1. Display first five rows and dataset shape
print("\nFirst five rows:")
print(df.head())

print("\nDataset shape (rows, columns):")
print(df.shape)

# 2. Check for missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nTotal missing values:")
print(df.isnull().sum().sum())

# 3. Calculate purchase rate
purchase_rate = df["Purchased"].mean() * 100

print(f"\nPurchase rate: {purchase_rate:.2f}%")

print("\nPurchase counts:")
print(df["Purchased"].value_counts().sort_index())

# 4. Compare purchasers and non-purchasers
print("\nAverage website visits and time on site by purchase status:")

group_comparison = df.groupby("Purchased")[
    ["Website_Visits", "Time_On_Site"]
].mean()

group_comparison.index = [
    "Non-purchasers (0)",
    "Purchasers (1)"
]

print(group_comparison.round(2))


# ==========================================
# PART B — BUILD THE LOGISTIC REGRESSION MODEL
# ==========================================

print("\n" + "=" * 50)
print("PART B — LOGISTIC REGRESSION MODEL")
print("=" * 50)

# Define features and target
X = df[["Website_Visits", "Time_On_Site"]]
y = df["Purchased"]

# Split data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("\nTraining set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)

# Create and train the model
model = LogisticRegression()
model.fit(X_train, y_train)

# Generate predictions
y_pred = model.predict(X_test)

# Predict probabilities for class 1 (purchase)
y_prob = model.predict_proba(X_test)[:, 1]

# Calculate evaluation metrics
accuracy = accuracy_score(y_test, y_pred)
precision = precision_score(y_test, y_pred, zero_division=0)
recall = recall_score(y_test, y_pred, zero_division=0)
f1 = f1_score(y_test, y_pred, zero_division=0)
roc_auc = roc_auc_score(y_test, y_prob)

print("\nModel Evaluation Metrics:")
print(f"Accuracy:  {accuracy:.4f}")
print(f"Precision: {precision:.4f}")
print(f"Recall:    {recall:.4f}")
print(f"F1-score:  {f1:.4f}")
print(f"ROC-AUC:   {roc_auc:.4f}")

# Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=[0, 1])

print("\nConfusion Matrix:")
print(cm)

# Classification report
print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    target_names=["Non-purchaser", "Purchaser"],
    zero_division=0
))


# ==========================================
# PART C — INTERPRET THE MODEL
# ==========================================

print("\n" + "=" * 50)
print("PART C — MODEL INTERPRETATION")
print("=" * 50)

# Display feature coefficients
coefficients = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_[0]
})

coefficients["Absolute_Coefficient"] = (
    coefficients["Coefficient"].abs()
)

coefficients = coefficients.sort_values(
    by="Absolute_Coefficient",
    ascending=False
)

print("\nFeature coefficients:")
print(coefficients.to_string(index=False))

# Identify the feature with the largest positive/negative coefficient
largest_feature = coefficients.iloc[0]

print(
    f"\nFeature with the largest absolute coefficient: "
    f"{largest_feature['Feature']}"
)
print(
    f"Coefficient: {largest_feature['Coefficient']:.4f}"
)

# Interpret the sign of each coefficient
print("\nCoefficient interpretation:")

for feature, coefficient in zip(X.columns, model.coef_[0]):
    if coefficient > 0:
        interpretation = (
            "Higher values are associated with higher purchase odds."
        )
    elif coefficient < 0:
        interpretation = (
            "Higher values are associated with lower purchase odds, "
            "holding the other feature constant."
        )
    else:
        interpretation = (
            "No linear change in purchase log-odds for this feature."
        )

    print(f"{feature}: {coefficient:.4f} -> {interpretation}")

# Intercept
print(f"\nModel intercept: {model.intercept_[0]:.4f}")

# Optional: convert coefficients into odds ratios
odds_ratios = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_[0],
    "Odds_Ratio": __import__("numpy").exp(model.coef_[0])
})

print("\nOdds ratios:")
print(odds_ratios.round(4).to_string(index=False))
