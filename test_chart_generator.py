
import pandas as pd

from src.chart_generator import generate_chart


df = pd.DataFrame({
    "MonthlyCharges": [70.5, 80.0, 45.5, 90.0, 65.0],
    "Contract": [
        "Month-to-month",
        "One year",
        "Month-to-month",
        "Two year",
        "One year"
    ],
    "Churn": ["Yes", "No", "Yes", "No", "Yes"]
})

plan = {
    "action": "group_aggregate",
    "column": "MonthlyCharges",
    "group_by": "Contract",
    "aggregation": "mean"
}

result = None

fig = generate_chart(df, plan, result)

if fig is not None:
    print("Chart generated successfully!")
    print("Chart type:", fig.data[0].type)
    fig.write_html("test_chart.html")
    print("Saved as test_chart.html")
else:
    print("No chart generated.")
