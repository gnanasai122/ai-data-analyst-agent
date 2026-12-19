
import pandas as pd

from src.analyst_agent import generate_analysis_plan


# Sample dataset for testing
df = pd.DataFrame({
    "customerID": ["A1", "A2", "A3", "A4"],
    "MonthlyCharges": [70.5, 80.0, 45.5, 90.0],
    "tenure": [12, 24, 6, 36],
    "Contract": [
        "Month-to-month",
        "One year",
        "Month-to-month",
        "Two year"
    ],
    "Churn": ["Yes", "No", "Yes", "No"]
})


question = "What is the average monthly charge?"

print("USER QUESTION:")
print(question)

print("\nASKING GEMINI TO GENERATE ANALYSIS PLAN...")

try:
    plan = generate_analysis_plan(df, question)

    print("\nGENERATED ANALYSIS PLAN:")
    print(plan)

except Exception as error:
    print("\nERROR:")
    print(error)
