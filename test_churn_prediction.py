
from pathlib import Path
import pandas as pd

from src.churn_prediction import train_churn_model

# Load Telco dataset
DATA_PATH = (
    Path.home()
    / "Downloads"
    / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

df = pd.read_csv(DATA_PATH)

print("\nTRAINING CHURN PREDICTION MODEL...")

result = train_churn_model(df)

# Model performance
print("\nMODEL PERFORMANCE")

for metric, value in result["metrics"].items():
    print(f"{metric}: {value}")

# Customer risk distribution
scored = result["scored_customers"]

print("\nCUSTOMER RISK DISTRIBUTION")

print(
    scored["Risk_Category"]
    .value_counts()
    .to_string()
)

# Display highest-risk customers
print("\nTOP 10 HIGH-RISK CUSTOMERS")

print(
    scored.head(10).to_string(index=False)
)
