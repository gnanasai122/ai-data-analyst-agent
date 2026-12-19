
from src.analyst_agent import generate_analysis_plan
from src.analysis_engine import execute_analysis


def analyze_question(df, question):
    try:
        # First, try to generate an analysis plan using Gemini.
        plan = generate_analysis_plan(df, question)

    except Exception:
        # Fallback for customer churn count questions.
        normalized_question = question.lower()

        churn_count_question = (
            "churn" in normalized_question
            and any(
                phrase in normalized_question
                for phrase in ["how many", "number of", "count"]
            )
        )

        if churn_count_question and "Churn" in df.columns:
            plan = {
                "action": "value_counts",
                "column": "Churn",
                "group_by": None,
                "aggregation": None
            }
        else:
            # If no supported fallback exists, show the original error.
            raise

    # Python executes the validated analysis plan.
    analysis_result = execute_analysis(df, plan)

    return {
        "question": question,
        "plan": plan,
        "result": analysis_result["result"],
        "description": analysis_result["description"]
    }
