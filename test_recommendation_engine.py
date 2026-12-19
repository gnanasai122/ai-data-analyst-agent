
import pandas as pd

from src.customer_segmentation import train_customer_segmentation
from src.churn_prediction import train_churn_model
from src.advanced_analysis import compare_customer_segments
from src.recommendation_engine import (
    generate_customer_recommendations
)


DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"


print("\nLOADING DATASET...")
df = pd.read_csv(DATA_PATH)

print("Dataset loaded:", df.shape)


print("\nRUNNING CUSTOMER SEGMENTATION...")
segmentation_results = train_customer_segmentation(
    df,
    n_clusters=4
)

print("Segmentation completed.")


print("\nRUNNING CHURN PREDICTION...")
churn_results = train_churn_model(df)

print("Churn prediction completed.")


print("\nRUNNING COMPARATIVE ANALYSIS...")
comparison_results = compare_customer_segments(
    segmentation_results["segmented_customers"],
    churn_results["all_customers_scored"]
)

print("Comparative analysis completed.")


print("\nGENERATING AI BUSINESS RECOMMENDATIONS...")
recommendations = generate_customer_recommendations(
    comparison_results
)


print("\n" + "=" * 75)
print("AI-POWERED CUSTOMER RETENTION RECOMMENDATIONS")
print("=" * 75)

print(recommendations)


# Save the AI-generated recommendations.
with open(
    "reports/customer_retention_recommendations.md",
    "w",
    encoding="utf-8"
) as file:
    file.write(recommendations)


print("\nREPORT GENERATED:")
print("reports/customer_retention_recommendations.md")

print("\nRECOMMENDATION ENGINE TEST COMPLETED!")
