# # 1. What is a Decision Tree?
# A Decision Tree makes predictions by asking a sequence of questions, splitting data into smaller groups until it reaches a prediction.

# # 2. Important terminology
# - Root node: The first question in the tree.
# - Decision node: A question that splits the data.
# - Leaf node: The final prediction.
# - Max depth: Maximum number of levels in the tree.
# - Overfitting: The tree memorizes training data and performs poorly on new data.
# - Pruning: Restricting tree complexity to improve generalization.

# # 3. How to build a Decision Tree
# from sklearn.tree import DecisionTreeClassifier
# model = DecisionTreeClassifier(    
#     max_depth=3,    
#     random_state=42)
# model.fit(X_train, y_train)
# y_pred = model.predict(X_test)
# y_prob = model.predict_proba(X_test)[:, 1]

