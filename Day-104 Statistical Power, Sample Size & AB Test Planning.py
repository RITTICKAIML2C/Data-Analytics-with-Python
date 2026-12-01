# # 1 — Statistical power
# Statistical power is the probability that a test detects a real effect of a specified size when that effect exists.

# # 2. Estimate sample size with Python
# from statsmodels.stats.power import TTestIndPower
# analysis = TTestIndPower()
# Standardized effect size
# effect_size = 0.5
# required_n = analysis.solve_power(
#     effect_size=effect_size,
#     alpha=0.05,
#     power=0.80,
#     ratio=1.0,
#     alternative="two-sided"
# )
# print("Required sample size per group:", round(required_n))
