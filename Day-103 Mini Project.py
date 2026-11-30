# # Mini Project — A/B Test Confidence Interval Analysis
# # Part A — Group KPI - Customer/order count - Mean and median order value - Sample standard deviation
# # Part B — Confidence interval - Calculate the 95% CI for Version A's mean. - Calculate the 95% CI for Version B's mean.
# # Part C — Compare version - Calculate the mean difference (B − A). - Calculate the 95% CI for the difference using Welch's method. - Run Welch's t-test and report the p-value.
# # Part D — Business decisio - Is the difference statistically significant? - What range of improvement is consistent with your confidence interval? - Would you roll out Version B immediately, or investigate anything else first?
# # Part E — Business insights. Write three insights using this format: Finding → Statistical evidence → Business recommendatiom Bonus: Why might a confidence interval be more useful to a business than a p-value alone?

import pandas as pd
from scipy import stats
import numpy as np

df = pd.DataFrame({
    "Version": ["A"] * 10 + ["B"] * 10,
    "Order_Value": [
        800, 750, 900, 820, 780,
        850, 790, 880, 760, 840,
        900, 950, 870, 920, 980,
        890, 940, 910, 960, 930
    ]
})

# Part A: Group KPIs
kpis = df.groupby("Version")["Order_Value"].agg(
    Order_Count="count",
    Mean="mean",
    Median="median",
    Sample_SD="std"
)
print("Part A: Group KPIs")
print(kpis.round(2))

# Part B: 95% confidence intervals for each mean
print("\nPart B: Mean confidence intervals")

for version, group in df.groupby("Version"):
    x = group["Order_Value"]
    n = len(x)
    mean = x.mean()
    se = x.std(ddof=1) / np.sqrt(n)
    t_critical = stats.t.ppf(0.975, df=n - 1)

    lower = mean - t_critical * se
    upper = mean + t_critical * se

    print(
        f"Version {version}: "
        f"Mean = {mean:.2f}, "
        f"95% CI = ({lower:.2f}, {upper:.2f})"
    )

# Part C: Welch's t-test and CI for B - A
A = df.loc[df["Version"] == "A", "Order_Value"]
B = df.loc[df["Version"] == "B", "Order_Value"]

mean_diff = B.mean() - A.mean()
percentage_uplift = mean_diff / A.mean() * 100

test = stats.ttest_ind(B, A, equal_var=False)

# Welch-Satterthwaite degrees of freedom
vA = A.var(ddof=1) / len(A)
vB = B.var(ddof=1) / len(B)

welch_df = (vA + vB)**2 / (
    vA**2 / (len(A) - 1)
    + vB**2 / (len(B) - 1)
)

se_diff = np.sqrt(vA + vB)
critical = stats.t.ppf(0.975, df=welch_df)

ci_lower = mean_diff - critical * se_diff
ci_upper = mean_diff + critical * se_diff

print("\nPart C: Comparison")
print(f"Mean difference (B - A): ₹{mean_diff:.2f}")
print(f"Percentage uplift: {percentage_uplift:.2f}%")
print(f"95% CI for difference: ₹{ci_lower:.2f} to ₹{ci_upper:.2f}")
print(f"Welch t-statistic: {test.statistic:.4f}")
print(f"Welch degrees of freedom: {welch_df:.2f}")
print(f"p-value: {test.pvalue:.8f}")

# Part D: Statistical decision
alpha = 0.05

if test.pvalue < alpha:
    print("\nReject H0: statistically significant difference.")
else:
    print("\nFail to reject H0: insufficient evidence of a difference.")
