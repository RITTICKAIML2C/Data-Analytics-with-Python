# # Part A — Group KPIs. Create a table with: Customer count, Mean order value, Median order value, Standard deviation
# # Part B — Hypothesis Test. Define: H0: the mean order value is equal for versions A and B, H1: the mean order value differs between versions A and B. Run Welch's t-test and report the p-value.
# # Part C — Business Impact. Calculate: Absolute difference in mean order value, Percentage uplift for version B relative to A
# # Part D — Decision. At a 5% significance level, state whether you reject or fail to reject H0. Then discuss whether version B should be adopted. Consider the effect size, implementation costs, and whether order value alone captures business success.
# # Part E — Analyst Insights. Write five insights using this structure: Finding → Statistical evidence → Business implication
# # ⭐ Bonus Challenge. Why can a result be statistically significant but not commercially meaningful?. For example, a very large experiment might detect an average order-value increase of just ₹2. Explain why a business should consider both statistical evidence and the size of the effect.
df = pd.DataFrame({
    "Version": [
        "A","A","A","A","A","A","A","A","A","A",
        "B","B","B","B","B","B","B","B","B","B"
    ],
    "Order_Value": [
        800, 750, 900, 820, 780,
        850, 790, 880, 760, 840,
        900, 950, 870, 920, 980,
        890, 940, 910, 960, 930
    ]
})
import pandas as pd

group_kpis = df.groupby("Version")["Order_Value"].agg(
    Customer_Count="count",
    Mean_Order_Value="mean",
    Median_Order_Value="median",
    Standard_Deviation="std"
)

print(group_kpis.round(2))

from scipy.stats import ttest_ind

A = df[df["Version"] == "A"]["Order_Value"]
B = df[df["Version"] == "B"]["Order_Value"]

t_stat, p_value = ttest_ind(A, B, equal_var=False)

print("t-statistic:", round(t_stat, 4))
print("p-value:", f"{p_value:.8f}")


