
import pandas as pd
from src.question_answering import analyze_question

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

try:
    answer = analyze_question(df, question)

    print("\nGENERATED ANALYSIS PLAN:")
    print(answer["plan"])

    print("\nFINAL ANALYSIS RESULT:")
    print(answer["result"])

    print("\nDESCRIPTION:")
    print(answer["description"])

except Exception as error:
    print("\nERROR:")
    print(error)
