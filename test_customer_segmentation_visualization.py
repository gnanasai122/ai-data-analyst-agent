
import pandas as pd

from src.customer_segmentation import train_customer_segmentation

from src.customer_segmentation_visualization import (
    create_segment_distribution_chart,
    create_segment_charges_chart,
    create_segment_scatter_chart
)


DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Convert TotalCharges
df["TotalCharges"] = pd.to_numeric(
    df["TotalCharges"],
    errors="coerce"
)

# Train segmentation model
result = train_customer_segmentation(
    df,
    n_clusters=4
)

segmented_customers = result["segmented_customers"]
cluster_summary = result["cluster_summary"]

# Generate charts
distribution_chart = create_segment_distribution_chart(
    segmented_customers
)

charges_chart = create_segment_charges_chart(
    cluster_summary
)

scatter_chart = create_segment_scatter_chart(
    segmented_customers
)

# Save charts
distribution_chart.write_html(
    "reports/customer_segment_distribution.html"
)

charges_chart.write_html(
    "reports/customer_segment_charges.html"
)

scatter_chart.write_html(
    "reports/customer_segment_scatter.html"
)

print("\nCUSTOMER SEGMENTATION VISUALIZATIONS COMPLETED")

print("1. customer_segment_distribution.html")
print("2. customer_segment_charges.html")
print("3. customer_segment_scatter.html")
