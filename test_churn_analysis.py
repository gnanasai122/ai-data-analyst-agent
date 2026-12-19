
from pathlib import Path
import pandas as pd

from src.churn_analysis import calculate_churn_by_contract

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_PATH = Path.home() / "Downloads" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"

df = pd.read_csv(DATA_PATH)

result = calculate_churn_by_contract(df)

print("\nCHURN ANALYSIS BY CONTRACT TYPE")
print(result.to_string(index=False))

print("\nHIGHEST CHURN CONTRACT TYPE")
highest = result.iloc[0]

print(f"Contract: {highest['Contract']}")
print(f"Churn Rate: {highest['Churn_Rate']}%")
