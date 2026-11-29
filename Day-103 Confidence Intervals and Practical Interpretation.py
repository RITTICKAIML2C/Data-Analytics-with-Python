# # 1. What is a confidence interval ?
# A confidence interval (CI) gives a range of plausible values for a population parameter, estimated from sample data.

# # 2. Calculate a confidence interval in Python
# import numpy as np
# from scipy import stats
# data = [800, 750, 900, 820, 780, 850, 790, 880, 760, 840]
# mean = np.mean(data)
# std = np.std(data, ddof=1)
# n = len(data)
# se = std / np.sqrt(n)
# margin = stats.t.ppf(0.975, df=n-1) * se
# lower = mean - margin
# upper = mean + margin
# print("Mean:", mean)
# print("95% CI:", lower, upper)

# # 3. Confidence intervals for A/B tests
# from scipy import stats
# import numpy as np
# A = np.array([800, 750, 900, 820, 780,
#               850, 790, 880, 760, 840])
# B = np.array([900, 950, 870, 920, 980,
#               890, 940, 910, 960, 930])
# mean_diff = B.mean() - A.mean()
# se = np.sqrt(A.var(ddof=1)/len(A) +
#              B.var(ddof=1)/len(B))
# df_num = (A.var(ddof=1)/len(A) +
#           B.var(ddof=1)/len(B))**2
# df_den = (
#     (A.var(ddof=1)/len(A))**2/(len(A)-1) +
#     (B.var(ddof=1)/len(B))**2/(len(B)-1)
# )
# df = df_num / df_den
# critical = stats.t.ppf(0.975, df)
# lower = mean_diff - critical * se
# upper = mean_diff + critical * se
# print("Mean difference:", mean_diff)
# print("95% CI:", lower, upper)
