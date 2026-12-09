# # Your practice tasks
# # 1. Run the code and report all five evaluation metrics.
# # 2. Identify the most important feature.
# # 3. Change learning_rate from 0.1 to 0.05. Compare the results.
# # 4. Explain why accuracy alone may be misleading when purchase classes are imbalanced.
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

# Create dataset
data = {
    "Age": [22, 25, 47, 52, 46, 56, 23, 28, 48, 50,
            21, 35, 41, 60, 29, 44, 33, 54, 26, 39],

    "Income": [25, 30, 80, 90, 75, 100, 28, 35, 85, 95,
               22, 55, 65, 110, 40, 78, 48, 105, 32, 68],

    "Website_Visits": [2, 3, 8, 9, 7, 10, 2, 4, 8, 9,
                       1, 5, 6, 10, 4, 7, 5, 9, 3, 6],

    "Purchased": [0, 0, 1, 1, 1, 1, 0, 0, 1, 1,
                  0, 0, 1, 1, 0, 1, 0, 1, 0, 1]
}

df = pd.DataFrame(data)

# Separate features and target
X = df[["Age", "Income", "Website_Visits"]]
y = df["Purchased"]

# Split dataset into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.25,
    random_state=42,
    stratify=y
)


# Function to train and evaluate the model
def evaluate_model(learning_rate):

    model = GradientBoostingClassifier(
        n_estimators=100,
        learning_rate=learning_rate,
        max_depth=2,
        random_state=42
    )

    # Train model
    model.fit(X_train, y_train)

    # Make predictions
    y_pred = model.predict(X_test)
    y_prob = model.predict_proba(X_test)[:, 1]

    # Calculate evaluation metrics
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

    print("\nLearning Rate:", learning_rate)
    print("-" * 35)

    print(f"Accuracy:  {accuracy:.4f}")
    print(f"Precision: {precision:.4f}")
    print(f"Recall:    {recall:.4f}")
    print(f"F1 Score:  {f1:.4f}")
    print(f"ROC-AUC:   {roc_auc:.4f}")

    # Feature importance
    importance = pd.Series(
        model.feature_importances_,
        index=X.columns
    ).sort_values(ascending=False)

    print("\nFeature Importance:")
    print(importance.round(4))

    print("\nMost Important Feature:", importance.idxmax())

    return model, {
        "Learning Rate": learning_rate,
        "Accuracy": accuracy,
        "Precision": precision,
        "Recall": recall,
        "F1 Score": f1,
        "ROC-AUC": roc_auc
    }, importance


# Task 1 and Task 2: Original learning rate
model_01, results_01, importance_01 = evaluate_model(0.1)

# Task 3: Reduced learning rate
model_005, results_005, importance_005 = evaluate_model(0.05)


# Compare evaluation metrics
comparison = pd.DataFrame(
    [results_01, results_005]
).set_index("Learning Rate")

print("\n\nLearning Rate Comparison:")
print(comparison.round(4))


# Compare feature importance
importance_comparison = pd.DataFrame({
    "LR = 0.1": importance_01,
    "LR = 0.05": importance_005
}).fillna(0)

print("\nFeature Importance Comparison:")
print(importance_comparison.round(4))


# Task 4: Demonstrate why accuracy can be misleading
print("\n\nClass Imbalance Example")
print("-" * 35)

actual_purchases = 50
actual_non_purchases = 950
total_customers = actual_purchases + actual_non_purchases

# Model predicts no purchase for every customer
correct_predictions = actual_non_purchases
accuracy = correct_predictions / total_customers

print(f"Total Customers: {total_customers}")
print(f"Actual Purchases: {actual_purchases}")
print(f"Actual Non-Purchases: {actual_non_purchases}")
print(f"Accuracy of always predicting no purchase: {accuracy:.2%}")
print("Recall for purchases: 0.00%")

