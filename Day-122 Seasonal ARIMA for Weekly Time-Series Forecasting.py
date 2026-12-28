# # 1. What is SARIMA?
# SARIMA stands for Seasonal Autoregressive Integrated Moving Average. It extends ARIMA to model repeating seasonal patterns.

# # 2. ARIMA vs. SARIMA
# Feature	ARIMA	SARIMA
# Trend and non-seasonal dynamics	Yes	Yes
# Explicit seasonal structure	No	Yes
# Weekly sales patterns	Not directly	Can model them
# Model complexity	Usually simpler	Usually more complex
# SARIMA is not automatically better. You still need to compare forecasts on data the model has not seen.

# # 3. Why seasonal differencing matters
# Seasonal differencing calculates the difference between an observation and the observation one season earlier

