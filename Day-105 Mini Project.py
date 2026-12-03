# # Part A — Campaign KPIs - Total customers per campaign. - Purchases and non-purchases per campaign. - Purchase rate for each campaign. - Identify the campaign with the highest purchase rate.
# # Part B — Statistical testing - State \(H_0\) and \(H_1\). - Create a contingency table. - Run the chi-square test of independence. - Report the p-value and decision at the 5% significance level.
# # Part C — Association strength - Calculate Cramér's V. - Explain what the result says about the strength of the relationship.
# # Part D — Business insight. Write three insights using: Finding → Statistical evidence → Business recommendation 
# # Bonus : Why shouldn't a business automatically allocate its entire marketing budget to the campaign with the highest observed purchase rate?
import pandas as pd

df = pd.DataFrame({
    "Campaign": (
        ["Email"] * 10 +
        ["SMS"] * 10 +
        ["Social_Media"] * 10
    ),
    "Purchase": [
        "Yes", "Yes", "Yes", "Yes", "Yes",
        "Yes", "No", "No", "No", "No",

        "Yes", "Yes", "Yes", "Yes", "No",
        "No", "No", "No", "No", "No",

        "Yes", "Yes", "Yes", "No", "No",
        "No", "No", "No", "No", "No"
    ]
})

print("=" * 50)
print("PART A — CAMPAIGN KPIs")
print("=" * 50)
campaign_kpis = pd.crosstab(
    df["Campaign"],
    df["Purchase"]
)
campaign_kpis = campaign_kpis.reindex(
    columns=["Yes", "No"],
    fill_value=0
)
campaign_kpis.columns = ["Purchases", "Non_Purchases"]
campaign_kpis["Total_Customers"] = (
    campaign_kpis["Purchases"] +
    campaign_kpis["Non_Purchases"]
)
campaign_kpis["Purchase_Rate (%)"] = (
    campaign_kpis["Purchases"] /
    campaign_kpis["Total_Customers"] * 100
)
print("Campaign Performance:")
print(campaign_kpis.round(2))
best_campaign = campaign_kpis["Purchase_Rate (%)"].idxmax()
best_rate = campaign_kpis.loc[best_campaign, "Purchase_Rate (%)"]
print(f"Highest Purchase Rate: {best_campaign}")
print(f"Purchase Rate: {best_rate:.2f}%")

print("=" * 50)
print("PART B — CHI-SQUARE TEST")
print("=" * 50)
print("H0: Campaign type and purchase behavior are independent.")
print("H1: Campaign type and purchase behavior are associated.")
contingency_table = pd.crosstab(
    df["Campaign"],
    df["Purchase"]
)
print(contingency_table)
chi2, p_value, dof, expected = chi2_contingency(
    contingency_table
)
print(f"Chi-square statistic: {chi2:.4f}")
print(f"Degrees of freedom: {dof}")
print(f"P-value: {p_value:.4f}")
print(pd.DataFrame(
    expected,
    index=contingency_table.index,
    columns=contingency_table.columns
).round(2))
alpha = 0.05
if p_value < alpha:
    print("Decision: Reject H0.")
    print("There is a statistically significant association between")
    print("campaign type and purchase behavior.")
else:
    print("Decision: Fail to reject H0.")
    print("There is insufficient evidence of an association")
    print("between campaign type and purchase behavior.")

print("=" * 50)
print("PART C — ASSOCIATION STRENGTH")
print("=" * 50)
n = contingency_table.to_numpy().sum()
min_dimension = min(contingency_table.shape) - 1
cramers_v = (chi2 / (n * min_dimension)) ** 0.5
print(f"Cramer's V: {cramers_v:.4f}")
if cramers_v < 0.1:
    strength = "Negligible"
elif cramers_v < 0.3:
    strength = "Small"
elif cramers_v < 0.5:
    strength = "Moderate"
else:
    strength = "Strong"
print(f"Association Strength: {strength}")
print("Note: These thresholds are approximate guidelines.")
print("=" * 50)
print("PART D — BUSINESS INSIGHTS")
print("=" * 50)
ranked_campaigns = campaign_kpis.sort_values(
    "Purchase_Rate (%)",
    ascending=False
)
print(
    f"Finding: {best_campaign} has the highest observed "
    f"purchase rate of {best_rate:.2f}%."
)
print(
    f"Statistical evidence: The observed campaign purchase "
    f"rates are:{campaign_kpis['Purchase_Rate (%)'].round(2)}"
)
print(
    "Business recommendation: Run a larger controlled test "
    "before shifting a substantial share of the budget "
    "toward the leading campaign."
)
print("Insight 2 — Statistical Significance")
if p_value < alpha:
    print(
        "Finding: Purchase behavior differs significantly "
        "across campaigns."
    )
    print(
        f"Statistical evidence: Chi-square = {chi2:.4f}, "
        f"p-value = {p_value:.4f} < 0.05."
    )
    print(
        "Business recommendation: Investigate campaign-level "
        "differences and validate them using a larger test."
    )
else:
    print(
        "Finding: The test does not establish a statistically "
        "significant relationship between campaign type "
        "and purchase behavior."
    )
    print(
        f"Statistical evidence: Chi-square = {chi2:.4f}, "
        f"p-value = {p_value:.4f} >= 0.05."
    )
    print(
        "Business recommendation: Do not treat the observed "
        "ranking as conclusive; collect more data before "
        "making major budget decisions."
    )

print("Insight 3 — Association Strength")
print(f"Finding: Cramer's V = {cramers_v:.4f}.")
print(
    f"Statistical evidence: The observed association is "
    f"classified as {strength.lower()} using the approximate "
    f"guidelines in this analysis."
)
print(
    "Business recommendation: Consider campaign cost, profit "
    "per purchase, customer lifetime value, and conversion "
    "volume alongside purchase rate."
)

print("\n" + "=" * 50)
print("BONUS — MARKETING BUDGET ALLOCATION")
print("=" * 50)

print("""
A business should not automatically allocate its entire
marketing budget to the campaign with the highest observed
purchase rate because:

1. Small samples can produce misleading rankings due to
   random variation.

2. A higher purchase rate does not necessarily mean a lower
   cost per purchase or higher profit.

3. Campaigns may reach different audiences, and performance
   may change as spending increases or audiences become saturated.

4. Other campaigns may contribute valuable customers,
   reach, or long-term customer relationships.

5. A controlled experiment with a larger sample can provide
   more reliable evidence before making major budget changes.

Recommendation: Test campaigns at an appropriate scale,
compare incremental profit and acquisition costs, and allocate
budget based on validated performance rather than purchase rate
alone.
""")
