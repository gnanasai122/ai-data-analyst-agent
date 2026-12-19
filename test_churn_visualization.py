
from pathlib import Path
import pandas as pd

from src.churn_analysis import calculate_churn_by_contract
from src.churn_visualization import create_churn_contract_chart

# Load dataset
DATA_PATH = Path.home() / "Downloads" / "WA_Fn-UseC_-Telco-Customer-Churn.csv"

df = pd.read_csv(DATA_PATH)

# Calculate churn statistics
churn_summary = calculate_churn_by_contract(df)

# Generate visualization
fig = create_churn_contract_chart(churn_summary)

# Save chart
fig.write_html("churn_contract_chart.html")

print("Churn visualization generated successfully!")
print("Chart saved as churn_contract_chart.html")
