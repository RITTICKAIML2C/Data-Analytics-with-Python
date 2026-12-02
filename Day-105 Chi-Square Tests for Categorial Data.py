# # 1. What is a chi-square test?
# A chi-square test helps determine whether categorical variables are associated or whether observed category counts differ from expected counts.

# # 2. Test of Independence
# H0 : Device type and purchase outcome are independent.
# H1 : Device type and purchase outcome are associated.

# # 3. Perform the test in Python 
import pandas as pd
from scipy.stats import chi2_contingency

table = pd.DataFrame(
    [[120, 280],
     [180, 220]],
    index=["Mobile", "Desktop"],
    columns=["Purchased", "Not_Purchased"]
)

chi2, p_value, dof, expected = chi2_contingency(table)

print("Observed counts:")
print(table)

print("\nExpected counts:")
print(pd.DataFrame(
    expected,
    index=table.index,
    columns=table.columns
).round(2))

print("\nChi-square statistic:", round(chi2, 4))
print("Degrees of freedom:", dof)
print("P-value:", round(p_value, 6))

if p_value < 0.05:
    print("Reject H0: evidence of an association.")
else:
    print("Fail to reject H0: insufficient evidence of an association.")

