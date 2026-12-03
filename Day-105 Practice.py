# # 1. Create a contingency table using pd.crosstab().
# # 2. Calculate purchase rates for members and non-members.
# # 3. Run a chi-square test of independence.
# # 4. Report the chi-square statistic, degrees of freedom, and p-value.
# # 5. Interpret the result at \(\alpha=0.05\).
# # 6. Calculate Cramér's V and explain whether the association appears weak or strong, with appropriate context.
import pandas as pd

df = pd.DataFrame({
    "Membership": [
        "Member", "Member", "Member", "Member",
        "Member", "Member", "Member", "Member",
        "Non-Member", "Non-Member", "Non-Member",
        "Non-Member", "Non-Member", "Non-Member",
        "Non-Member", "Non-Member"
    ],
    "Purchase": [
        "Yes", "Yes", "Yes", "Yes",
        "Yes", "No", "No", "No",
        "Yes", "Yes", "No", "No",
        "No", "No", "No", "No"
    ]
})

import pandas as pd
from scipy.stats import chi2_contingency
contingency_table = pd.crosstab(
    df["Membership"],
    df["Purchase"]
)

print("Contingency Table:")
print(contingency_table)

purchase_rates = (
    df.assign(Purchased=df["Purchase"].eq("Yes"))
      .groupby("Membership")["Purchased"]
      .mean() * 100
)

print("Purchase Rates:")
print(purchase_rates.round(2).astype(str) + "%")

chi2, p_value, degrees_of_freedom, expected = chi2_contingency(
    contingency_table
)

print("Chi-Square Test Results:")
print(f"Chi-square statistic: {chi2:.4f}")
print(f"Degrees of freedom: {degrees_of_freedom}")
print(f"P-value: {p_value:.4f}")
print("Expected Frequencies:")
print(pd.DataFrame(
    expected,
    index=contingency_table.index,
    columns=contingency_table.columns
).round(2))

alpha = 0.05
if p_value < alpha:
    print("Reject H0: There is a statistically significant association.")
else:
    print("Fail to reject H0: There is insufficient evidence of an association.")


n = contingency_table.to_numpy().sum()
min_dimension = min(contingency_table.shape) - 1
cramers_v = (chi2 / (n * min_dimension)) ** 0.5
print("Cramer's V: {cramers_v:.4f}")
