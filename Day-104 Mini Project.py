# # 3. Mini Project — Plan an A/B Test
# # A company wants to test whether a new checkout page improves conversion rate. Your tasks
# # Part A — Calculate the KPI - Conversion rate for A and B. - Absolute difference in percentage points. - Relative percentage uplift for B versus A.
# # Part B — Test the difference - Define \(H_0\) and \(H_1\). - Use a two-proportion z-test with statsmodels.stats.proportion.proportions_ztest. - Report the p-value and interpret it at \(\alpha = 0.05\).
# # Part C — Plan the next experiment - Explain statistical power and minimum detectable effect in your own words. - Explain why 100 visitors per group may be insufficient to detect a small conversion improvement. - Identify two factors that influence required sample size.
# # Part D — Business recommendation. Write three insights in this format: Finding → Statistical evidence → Business recommendation, Bonus: Why shouldn't a company stop an A/B test early just because the p-value briefly drops below 0.05?
import pandas as pd

df = pd.DataFrame({
    "Version": ["A", "B"],
    "Visitors": [5000, 5000],
    "Purchases": [400, 450]
})

df["Conversion_Rate"] = (
    df["Purchases"] / df["Visitors"] * 100
)

print(df)
import numpy as np
import pandas as pd
from statsmodels.stats.proportion import proportions_ztest
# Create DataFrame
df = pd.DataFrame(
    {"Version": ["A", "B"], "Visitors": [5000, 5000], "Purchases": [400, 450]}
)

# Calculate Conversion Rate (%)
df["Conversion_Rate"] = (df["Purchases"] / df["Visitors"]) * 100
print(df.to_string(index=False))
print()

# Extract individual metrics for comparisons
rate_a = df.loc[df["Version"] == "A", "Conversion_Rate"].values[0]
rate_b = df.loc[df["Version"] == "B", "Conversion_Rate"].values[0]

# Absolute difference in percentage points
abs_diff = rate_b - rate_a

# Relative percentage uplift for B versus A
rel_uplift = (rate_b - rate_a) / rate_a * 100

print(f"Conversion Rate for A: {rate_a:.2f}%")
print(f"Conversion Rate for B: {rate_b:.2f}%")
print(f"Absolute Difference: {abs_diff:.2f} percentage points")
print(f"Relative Percentage Uplift (B vs A): {rel_uplift:.2f}%")

print("\n" + "=" * 40 + "\n")
print("=== PART B: TWO-PROPORTION Z-TEST ===")
print("Hypotheses:")
print("  H0: p_A = p_B (No difference in conversion rates)")
print("  H1: p_A != p_B (Significant difference in conversion rates)\n")

successes = np.array(
    [
        df.loc[df["Version"] == "B", "Purchases"].values[0],
        df.loc[df["Version"] == "A", "Purchases"].values[0],
    ]
)
nobs = np.array(
    [
        df.loc[df["Version"] == "B", "Visitors"].values[0],
        df.loc[df["Version"] == "A", "Visitors"].values[0],
    ]
)
z_stat, p_value = proportions_ztest(successes, nobs)

print(f"Z-statistic: {z_stat:.4f}")
print(f"P-value:     {p_value:.4f}")

# Interpret at alpha = 0.05
alpha = 0.05
print(f"Significance Level (alpha): {alpha}")

if p_value < alpha:
    print(
        "Result: Reject H0. The observed difference is statistically significant."
    )
else:
    print(
        "Result: Fail to reject H0. The observed difference is not statistically significant at the 5% level."
    )
