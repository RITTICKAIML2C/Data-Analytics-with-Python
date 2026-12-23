# # 1. What Is Seasonality?
# Seasonality is a pattern that repeats at regular intervals.

# # 2. 2. Method 1 — Rolling Z-Score
# Advantages
# - Easy to understand.
# - Straightforward to implement.
# - Adapts to changing historical averages.
# Limitations
# - May not account for weekly seasonality.
# - Can be influenced by extreme historical observations.
# - May struggle when the underlying trend changes rapidly.

# # 3. Method 2 — Same-Weekday Historical Baseline
# Instead of comparing Monday's sales with every day in the previous week, compare Monday with previous Mondays.

