# # 1. What Is Statistical Anomaly Detection?
# Statistical anomaly detection identifies observations that differ substantially from the overall distribution of a variable.

# # 2. Z-Score Method
# A Z-score measures how many standard deviations an observation is from the mean.

# # 3. Interquartile Range (IQR)
# IQR is a robust way to detect outliers using quartiles.

# # Why use IQR?
# Unlike the mean and standard deviation, quartiles are relatively resistant to extreme observations.
# IQR is particularly useful when analyzing skewed data, such as customer spending or transaction amounts, although its performance depends on the distribution and business context.

# # 4. Modified Z-Score
# The Modified Z-score uses the median and median absolute deviation (MAD), making it more robust to extreme values.

# # Business analyst's rule
# Never select an anomaly-detection method solely because it flags more observations.
# The right method depends on the distribution, the business problem, the cost of false positives, and whether historical data is available for validation.
