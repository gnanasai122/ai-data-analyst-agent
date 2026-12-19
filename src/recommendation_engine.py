
import json

from src.analyst_agent import get_gemini_client, GEMINI_MODEL


def prepare_comparison_context(comparison_results):
    """
    Convert verified customer comparison results
    into JSON-safe context for Gemini.
    """

    summary = comparison_results["segment_comparison"]
    customers = comparison_results["combined_customers"]

    segment_records = summary.to_dict(orient="records")

    # Identify segments using actual calculated values.
    highest_risk_segment = summary.loc[
        summary["Average_Churn_Risk"].idxmax()
    ].to_dict()

    highest_high_risk_segment = summary.loc[
        summary["High_Risk_Percentage"].idxmax()
    ].to_dict()

    highest_revenue_segment = summary.loc[
        summary["Total_Monthly_Charges"].idxmax()
    ].to_dict()

    context = {
        "matched_customer_count": int(
            comparison_results["matched_customer_count"]
        ),
        "total_segments": int(len(summary)),
        "segment_comparison": segment_records,
        "highest_average_churn_risk_segment": (
            highest_risk_segment
        ),
        "highest_high_risk_percentage_segment": (
            highest_high_risk_segment
        ),
        "highest_total_monthly_charges_segment": (
            highest_revenue_segment
        ),
        "risk_category_distribution": {
            str(category): int(count)
            for category, count in (
                customers["Risk_Category"]
                .value_counts()
                .items()
            )
        }
    }

    return context


def generate_customer_recommendations(comparison_results):
    """
    Generate AI-powered customer retention recommendations.

    Python calculates the actual business metrics.
    Gemini interprets the verified results and
    suggests practical business actions.
    """

    client = get_gemini_client()

    context = prepare_comparison_context(
        comparison_results
    )

    prompt = f"""
You are a senior Business Intelligence Analyst
and Customer Retention Strategist.

Analyze the following verified customer segmentation
and churn-risk comparison results.

VERIFIED CUSTOMER ANALYSIS:
{json.dumps(context, indent=2, default=str)}

YOUR OBJECTIVE:

Help a business understand its customer segments,
identify retention priorities, and develop practical
customer retention strategies.

STRICT RULES:

1. Use only the supplied metrics.
2. Never invent customer counts, percentages, revenue,
   churn rates, or other numerical values.
3. Average_Churn_Risk represents an average predicted
   churn-risk score, not an actual churn percentage.
4. High_Risk_Percentage represents the percentage of
   customers classified as High by the supplied model.
5. Do not claim that customers will definitely churn.
6. Do not claim that a segment causes churn.
7. Distinguish model predictions from actual business outcomes.
8. Do not assume a customer segment's behavior beyond
   the supplied metrics.
9. If risk categories and average risk scores appear
   different, explain that they measure different things.
10. Recommendations must be practical and relevant to
    the supplied findings.

RESPONSE FORMAT:

### 1. Overall Business Summary
Summarize the customer base and the most important findings.

### 2. Segment-by-Segment Analysis
For every segment, explain:
- Customer characteristics based on available metrics.
- Average predicted churn-risk score.
- Monthly charge profile.
- Potential business importance.

### 3. Priority Customer Segment
Identify which segment should be investigated first.
Explain your choice using verified metrics.

### 4. Customer Retention Strategies
Provide specific, practical strategies for the
segments that need attention.

### 5. Revenue Opportunities
Identify segments with higher total monthly charges
and suggest responsible ways to retain their customers.

### 6. Recommended Business Actions
Give five prioritized actions the business could take.

### 7. Limitations
Mention that predicted churn risk is not confirmed churn
and that recommendations should be validated using
actual customer behavior and business experiments.

Use clear, professional language that a business manager
and beginner data analyst can understand.
"""

    try:
        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty recommendation response."
            )

        return response.text

    except Exception as error:
        raise RuntimeError(
            f"Customer recommendation generation failed: {error}"
        ) from error
