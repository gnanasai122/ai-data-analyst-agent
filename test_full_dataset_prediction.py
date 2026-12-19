
import pandas as pd

from src.churn_prediction import train_churn_model

DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"

print("Loading dataset...")

# Read CSV directly using Pandas
df = pd.read_csv(DATA_PATH)

# Apply the same TotalCharges conversion used by your loader
if "TotalCharges" in df.columns:
    df["TotalCharges"] = pd.to_numeric(
        df["TotalCharges"],
        errors="coerce"
    )

print("Dataset loaded successfully!")
print("Dataset shape:", df.shape)

print("\nTraining models...")

results = train_churn_model(df)

all_customers = results["all_customers_scored"]

print("\nFULL DATASET CUSTOMER RISK REPORT")
print("=" * 45)

print("Total customers:", len(all_customers))

print("\nRisk distribution:")

print(
    all_customers["Risk_Category"].value_counts()
)

print("\nTop 10 high-risk customers:")

print(
    all_customers.head(10).to_string(index=False)
)

all_customers.to_csv(
    "reports/full_customer_risk_report.csv",
    index=False
)

print("\nCSV report generated successfully!")
