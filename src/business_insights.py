
import json
import pandas as pd

from src.analyst_agent import get_gemini_client, GEMINI_MODEL


# ------------------------------------------------
# 1. CONVERT RESULTS INTO JSON-SAFE DATA
# ------------------------------------------------

def prepare_result(result):
    """
    Convert Python analysis results into a format
    that Gemini can understand.
    """

    if isinstance(result, pd.DataFrame):
        return result.head(100).to_dict(orient="records")

    if isinstance(result, pd.Series):
        return result.to_dict()

    if isinstance(result, dict):
        return result

    if isinstance(result, (list, tuple)):
        return list(result)

    if hasattr(result, "item"):
        return result.item()

    return result


# ------------------------------------------------
# 2. GENERATE ADDITIONAL VERIFIED CONTEXT
# ------------------------------------------------

def prepare_context(df, plan, result):
    """
    Prepare dataset information and verified
    analysis results for Gemini.
    """

    context = {
        "total_rows": int(len(df)),
        "total_columns": int(len(df.columns)),
        "analysis_action": plan.get("action"),
        "analysis_column": plan.get("column"),
        "group_by": plan.get("group_by"),
        "aggregation": plan.get("aggregation"),
        "analysis_result": prepare_result(result)
    }

    # Calculate category percentages using Python.
    # This is useful for value_counts questions.

    if (
        plan.get("action") == "value_counts"
        and isinstance(result, dict)
    ):

        counts = {}

        for category, count in result.items():
            try:
                counts[str(category)] = int(count)
            except (TypeError, ValueError):
                continue

        total = sum(counts.values())

        if total > 0:
            context["category_percentages"] = {
                category: round(
                    count / total * 100, 2
                )
                for category, count in counts.items()
            }

    return context


# ------------------------------------------------
# 3. GENERATE BUSINESS INSIGHTS
# ------------------------------------------------

def generate_business_insights(
    df,
    question,
    plan,
    result,
    description
):
    """
    Generate business insights using Gemini.

    Python performs calculations.
    Gemini interprets the verified results.
    """

    client = get_gemini_client()

    context = prepare_context(
        df,
        plan,
        result
    )

    prompt = f"""
You are a professional Data Analyst and Business Intelligence expert.

Your task is to interpret the results of a data analysis
and explain their business meaning.

USER QUESTION:
{question}

PYTHON ANALYSIS DESCRIPTION:
{description}

VERIFIED DATASET AND ANALYSIS RESULTS:
{json.dumps(context, indent=2, default=str)}

STRICT RULES:

1. Use only the supplied dataset information and analysis results.
2. Do not invent statistics, values, trends, or relationships.
3. Do not claim causation from a simple statistical result.
4. Use supplied percentages when available.
5. Clearly distinguish observations from recommendations.
6. If the available results are insufficient for a conclusion,
   explain what additional analysis is needed.
7. Do not pretend that you analyzed the entire dataset
   beyond the supplied information.
8. Keep the explanation understandable for a beginner.

FORMAT YOUR RESPONSE USING THESE SECTIONS:

### 1. Key Finding
Explain the main result in simple language.

### 2. Business Interpretation
Explain what the result could mean for the business.

### 3. Important Observations
List relevant observations supported by the results.

### 4. Business Recommendations
Provide practical recommendations based on the findings.

### 5. Further Analysis
Suggest useful additional questions or analyses.

Do not repeat unsupported numerical claims.
"""

    try:

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        if not response.text:
            raise ValueError(
                "Gemini returned an empty business insight response."
            )

        return response.text

    except Exception as error:

        raise RuntimeError(
            f"Business insight generation failed: {error}"
        ) from error
