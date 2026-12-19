
import os
import json
from pathlib import Path

from dotenv import load_dotenv
from google import genai


# -----------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# -----------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent.parent
ENV_PATH = PROJECT_ROOT / ".env"

load_dotenv(ENV_PATH)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
GEMINI_MODEL = os.getenv(
    "GEMINI_MODEL",
    "gemini-3.8-flash"
)


# -----------------------------------------
# 2. CREATE GEMINI CLIENT
# -----------------------------------------

def get_gemini_client():

    if not GEMINI_API_KEY:
        raise ValueError(
            "GEMINI_API_KEY is missing. Check your .env file."
        )

    return genai.Client(api_key=GEMINI_API_KEY)


# -----------------------------------------
# 3. BASIC GEMINI QUESTION
# -----------------------------------------

def ask_gemini(prompt):

    try:
        client = get_gemini_client()

        response = client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt
        )

        if not response.text:
            return "Gemini returned an empty response."

        return response.text

    except Exception as error:
        return f"Gemini API Error: {error}"


# -----------------------------------------
# 4. GENERATE DATA ANALYSIS PLAN
# -----------------------------------------

def generate_analysis_plan(df, question):
    """
    Ask Gemini to convert a natural-language
    question into a structured analysis plan.

    Gemini does not execute calculations.
    Python performs all actual analysis.
    """

    client = get_gemini_client()

    columns = df.columns.tolist()

    numerical_columns = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_columns = df.select_dtypes(
        include=["object", "category", "bool"]
    ).columns.tolist()

    allowed_actions = [
        "row_count",
        "column_list",
        "missing_values",
        "duplicate_count",
        "mean",
        "median",
        "sum",
        "min",
        "max",
        "value_counts",
        "group_aggregate",
        "correlation"
    ]

    prompt = f"""
You are an AI Data Analyst Agent.

Your task is to convert the user's question
into ONE valid JSON analysis plan.

DATASET INFORMATION:

Columns:
{json.dumps(columns)}

Numerical columns:
{json.dumps(numerical_columns)}

Categorical columns:
{json.dumps(categorical_columns)}

Allowed actions:
{json.dumps(allowed_actions)}

Allowed aggregation values for group_aggregate:
["mean", "sum", "count"]

USER QUESTION:
{question}

RULES:

1. Return ONLY valid JSON.
2. Never calculate or invent numerical results.
3. Use exact column names from the dataset.
4. For average questions, use action "mean".
5. For median questions, use action "median".
6. For total/sum questions, use action "sum".
7. For minimum questions, use action "min".
8. For maximum questions, use action "max".
9. For counting rows/customers, use "row_count".
10. For category counts, use "value_counts".
11. For grouped analysis, use "group_aggregate".
12. For missing values, use "missing_values".
13. For duplicate rows, use "duplicate_count".
14. For correlations, use "correlation".
15. If the question cannot be handled by these actions,
    use action "unsupported".

JSON FORMAT:

{{
    "action": "mean",
    "column": "MonthlyCharges",
    "group_by": null,
    "aggregation": null
}}

For grouped analysis:

{{
    "action": "group_aggregate",
    "column": "MonthlyCharges",
    "group_by": "Contract",
    "aggregation": "mean"
}}

For row count:

{{
    "action": "row_count",
    "column": null,
    "group_by": null,
    "aggregation": null
}}
"""

    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt
    )

    if not response.text:
        raise ValueError("Gemini returned an empty analysis plan.")

    # Remove optional Markdown JSON formatting
    raw_response = response.text.strip()

    if raw_response.startswith("```"):
        raw_response = raw_response.replace(
            "```json", ""
        ).replace("```", "").strip()

    plan = json.loads(raw_response)

    if not isinstance(plan, dict):
        raise ValueError("Gemini returned an invalid plan.")

    # -----------------------------------------
    # 5. VALIDATE THE ANALYSIS PLAN
    # -----------------------------------------

    action = plan.get("action")

    if action not in allowed_actions:
        raise ValueError(
            f"Unsupported analysis action: {action}"
        )

    column = plan.get("column")
    group_by = plan.get("group_by")
    aggregation = plan.get("aggregation")

    if column is not None and column not in columns:
        raise ValueError(
            f"Invalid dataset column: {column}"
        )

    if group_by is not None and group_by not in columns:
        raise ValueError(
            f"Invalid grouping column: {group_by}"
        )

    if action in [
        "mean", "median", "sum", "min", "max"
    ]:
        if column not in numerical_columns:
            raise ValueError(
                "A valid numerical column is required."
            )

    if action == "value_counts" and column is None:
        raise ValueError(
            "A column is required for value counts."
        )

    if action == "group_aggregate":

        if column not in numerical_columns:
            raise ValueError(
                "A numerical column is required for grouping."
            )

        if group_by is None:
            raise ValueError(
                "A grouping column is required."
            )

        if aggregation not in ["mean", "sum", "count"]:
            raise ValueError(
                "Invalid grouping aggregation."
            )

    return plan
