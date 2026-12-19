
from pathlib import Path
import pandas as pd

from src.churn_prediction import train_churn_model

from src.churn_prediction_visualization import (
    create_risk_distribution_chart,
    create_confusion_matrix_chart
)

# Load dataset
DATA_PATH = (
    Path.home()
    / "Downloads"
    / "WA_Fn-UseC_-Telco-Customer-Churn.csv"
)

df = pd.read_csv(DATA_PATH)

# Train model
print("Training churn prediction model...")

result = train_churn_model(df)

# Generate risk distribution chart
risk_fig = create_risk_distribution_chart(
    result["scored_customers"]
)

risk_fig.write_html(
    "customer_risk_distribution.html"
)

# Generate confusion matrix chart
matrix_fig = create_confusion_matrix_chart(
    result["metrics"]
)

matrix_fig.write_html(
    "churn_confusion_matrix.html"
)

print("\nVisualizations generated successfully!")
print("1. customer_risk_distribution.html")
print("2. churn_confusion_matrix.html")
