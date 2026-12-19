
import pandas as pd

from src.customer_segmentation import train_customer_segmentation


# Dataset location
DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Convert TotalCharges into numeric values
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Train segmentation model
result = train_customer_segmentation(
    df,
    n_clusters=4
)

# Display results
print("\nCUSTOMER SEGMENTATION COMPLETED")

print("\nSILHOUETTE SCORE:")
print(round(result["silhouette_score"], 4))

print("\nCUSTOMER COUNT:")
print(len(result["segmented_customers"]))

print("\nCLUSTER SUMMARY:")
print(result["cluster_summary"].round(2).to_string(index=False))

print("\nSAMPLE SEGMENTED CUSTOMERS:")
print(
    result["segmented_customers"]
    .head(10)
    .to_string(index=False)
)

# Save segmentation report
result["segmented_customers"].to_csv(
    "reports/customer_segmentation_report.csv",
    index=False
)

print("\nReport saved to reports/customer_segmentation_report.csv")
