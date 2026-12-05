# # Part A — Exploratory analysis
# # - Check shape, missing values, and churn rate.
# # - Compare average tenure, monthly charges, and support calls between churned and retained customers.
# # Part B — Model building
# # - Use a 75/25 train-test split with random_state=42 and stratify=y.
# # - Train a logistic regression model using all three features.
# # - Calculate accuracy, precision, recall, F1-score, ROC-AUC, and the confusion matrix.
# # Part C — Business interpretation
# # - Identify which features have positive or negative coefficients.
# # - Explain which customers the model may help the company identify.
# # - Explain one limitation of this small dataset.
# # Part D — Business recommendations
# # Write three insights using:
# # Finding → Model/statistical evidence → Business recommendation
# # Bonus: Why might recall be more important than accuracy when identifying customers at risk of churn?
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
import numpy as np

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

# ==================================================
# DATASET
# ==================================================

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

print("=" * 60)
print("PART A — EXPLORATORY DATA ANALYSIS")
print("=" * 60)

# 1. Dataset shape
print("\nDataset shape (rows, columns):")
print(df.shape)

print("\nFirst five rows:")
print(df.head())

# 2. Missing values
print("\nMissing values in each column:")
print(df.isnull().sum())

print("\nTotal missing values:", df.isnull().sum().sum())

# 3. Churn rate
churn_rate = df["Churn"].mean() * 100

print(f"\nOverall churn rate: {churn_rate:.2f}%")

print("\nChurn counts (0 = Retained, 1 = Churned):")
print(df["Churn"].value_counts().sort_index())

# 4. Compare churned and retained customers
comparison = df.groupby("Churn")[
    ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
].mean()

comparison.index = ["Retained", "Churned"]

print("\nAverage customer characteristics:")
print(comparison.round(2))

# Optional: compare medians as well
print("\nMedian customer characteristics:")
print(
    df.groupby("Churn")[
        ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
    ].median().rename(index={0: "Retained", 1: "Churned"})
)


print("\n" + "=" * 60)
print("PART B — LOGISTIC REGRESSION MODEL")
print("=" * 60)

# Define features and target
X = df[
    ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
]
y = df["Churn"]

# Train-test split: 75% training, 25% testing
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)

print("\nTraining set shape:", X_train.shape)
print("Testing set shape:", X_test.shape)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Predictions
y_pred = model.predict(X_test)
y_prob = model.predict_proba(X_test)[:, 1]

# Evaluation metrics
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

print("\nConfusion Matrix Interpretation:")
print("Rows = Actual classes; columns = Predicted classes")
print("Top-left: True negatives (correctly retained)")
print("Top-right: False positives (incorrectly flagged)")
print("Bottom-left: False negatives (missed churners)")
print("Bottom-right: True positives (correctly identified churners)")

# Classification report
print("\nClassification Report:")
print(classification_report(
    y_test,
    y_pred,
    labels=[0, 1],
    target_names=["Retained", "Churned"],
    zero_division=0
))


print("\n" + "=" * 60)
print("PART C — BUSINESS INTERPRETATION")
print("=" * 60)

# Coefficients
coefficients = pd.DataFrame({
    "Feature": X.columns,
    "Coefficient": model.coef_[0]
})

coefficients["Odds_Ratio"] = np.exp(
    coefficients["Coefficient"]
)

print("\nModel coefficients and odds ratios:")
print(coefficients.round(4).to_string(index=False))

print("\nCoefficient interpretation:")

for feature, coefficient in zip(X.columns, model.coef_[0]):
    if coefficient > 0:
        print(
            f"{feature}: Positive coefficient. Higher values are "
            "associated with higher churn odds, holding other "
            "features constant."
        )
    elif coefficient < 0:
        print(
            f"{feature}: Negative coefficient. Higher values are "
            "associated with lower churn odds, holding other "
            "features constant."
        )
    else:
        print(
            f"{feature}: Zero coefficient. No linear contribution "
            "to churn log-odds in this fitted model."
        )

print(f"\nModel intercept: {model.intercept_[0]:.4f}")

# Identify the largest coefficient by absolute magnitude
largest_feature = coefficients.loc[
    coefficients["Coefficient"].abs().idxmax()
]

print(
    "\nLargest absolute coefficient:",
    largest_feature["Feature"],
    f"({largest_feature['Coefficient']:.4f})"
)

print("\nCustomers the model may help identify:")
print(
    "The model estimates which customers have a higher probability "
    "of churn based on tenure, monthly charges, and support calls."
)
print(
    "The company can use these risk estimates to prioritize "
    "retention outreach, investigate service issues, and evaluate "
    "suitable retention offers."
)

print("\nDataset limitation:")
print(
    "This dataset contains only 30 customers, so the model may "
    "not generalize well to the company's wider customer base. "
    "The small test set also makes evaluation metrics unstable."
)

print("\n" + "=" * 60)
print("PART D — BUSINESS RECOMMENDATIONS")
print("=" * 60)

# Calculate differences between churned and retained customers
group_means = df.groupby("Churn")[
    ["Tenure_Months", "Monthly_Charges", "Support_Calls"]
].mean()

churned_means = group_means.loc[1]
retained_means = group_means.loc[0]

# Recommendation 1: Tenure
print("\n1. Customer tenure")
print(
    f"Finding: Churned customers have average tenure of "
    f"{churned_means['Tenure_Months']:.2f} months, compared with "
    f"{retained_means['Tenure_Months']:.2f} months for retained "
    "customers."
)
print(
    "Evidence: Group-level averages and the fitted tenure "
    f"coefficient ({model.coef_[0][0]:.4f})."
)
print(
    "Recommendation: Build an onboarding and early-engagement "
    "program for new customers, then monitor whether it improves "
    "retention."
)

# Recommendation 2: Monthly charges
print("\n2. Monthly charges")
print(
    f"Finding: Churned customers have average monthly charges of "
    f"{churned_means['Monthly_Charges']:.2f}, compared with "
    f"{retained_means['Monthly_Charges']:.2f} for retained customers."
)
print(
    "Evidence: Group-level averages and the fitted monthly-charges "
    f"coefficient ({model.coef_[0][1]:.4f})."
)
print(
    "Recommendation: Review pricing, plan suitability, and "
    "perceived value. Test targeted plan adjustments before "
    "offering discounts broadly."
)

# Recommendation 3: Support calls
print("\n3. Customer support")
print(
    f"Finding: Churned customers average "
    f"{churned_means['Support_Calls']:.2f} support calls, compared "
    f"with {retained_means['Support_Calls']:.2f} for retained customers."
)
print(
    "Evidence: Group-level averages and the fitted support-calls "
    f"coefficient ({model.coef_[0][2]:.4f})."
)
print(
    "Recommendation: Identify recurring complaints, resolve "
    "unresolved issues quickly, and follow up with customers "
    "after support interactions."
)

print("\n" + "=" * 60)
print("BONUS — RECALL VS ACCURACY")
print("=" * 60)

print(
    "Recall measures the proportion of actual churners correctly "
    "identified by the model."
)
print(
    "Higher recall can help the company miss fewer at-risk customers "
    "and provide retention support before they leave."
)
print(
    "Accuracy alone can be misleading when one class is much more "
    "common than the other."
)
print(
    "However, recall should be balanced with precision and the cost "
    "of retention campaigns, because excessive false alarms can "
    "waste resources."
)
