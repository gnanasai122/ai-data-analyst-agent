
import pandas as pd

from src.customer_segmentation import train_customer_segmentation
from src.churn_prediction import train_churn_model
from src.advanced_analysis import compare_customer_segments


DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"


print("\nLOADING DATASET...")
df = pd.read_csv(DATA_PATH)

print("Dataset loaded:", df.shape)

print("\nRUNNING CUSTOMER SEGMENTATION...")
segmentation_results = train_customer_segmentation(
    df,
    n_clusters=4
)

segmented_customers = segmentation_results["segmented_customers"]

print("Segmentation completed.")

print("\nRUNNING CHURN PREDICTION...")
churn_results = train_churn_model(df)

all_customers_scored = churn_results["all_customers_scored"]

print("Churn prediction completed.")

print("\nCOMPARING CUSTOMER SEGMENTS...")
comparison_results = compare_customer_segments(
    segmented_customers,
    all_customers_scored
)

summary = comparison_results["segment_comparison"]

print("\nCUSTOMER SEGMENT COMPARISON")
print("=" * 70)
print(summary.to_string(index=False))

print("\nMATCHED CUSTOMERS:")
print(comparison_results["matched_customer_count"])

# Save the comparison report.
summary.to_csv(
    "reports/advanced_segment_comparison.csv",
    index=False
)

comparison_results["combined_customers"].to_csv(
    "reports/combined_customer_analysis.csv",
    index=False
)

print("\nREPORTS GENERATED:")
print("1. reports/advanced_segment_comparison.csv")
print("2. reports/combined_customer_analysis.csv")

print("\nADVANCED ANALYSIS TEST COMPLETED SUCCESSFULLY!")
