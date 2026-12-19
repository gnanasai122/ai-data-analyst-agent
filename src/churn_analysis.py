
import pandas as pd


def calculate_churn_by_contract(df):
    """
    Calculate customer count, churn count, and churn rate
    for each contract type.
    """

    required_columns = ["Contract", "Churn"]

    for column in required_columns:
        if column not in df.columns:
            raise ValueError(f"Required column '{column}' is missing.")

    analysis_df = df[required_columns].copy()

    # Remove rows with missing contract or churn values
    analysis_df = analysis_df.dropna(subset=required_columns)

    # Calculate total customers and churned customers
    summary = analysis_df.groupby("Contract").agg(
        Total_Customers=("Churn", "count"),
        Churned_Customers=(
            "Churn",
            lambda values: (values.astype(str).str.strip().str.lower() == "yes").sum()
        )
    )

    # Calculate churn rate
    summary["Churn_Rate"] = (
        summary["Churned_Customers"] / summary["Total_Customers"] * 100
    ).round(2)

    # Sort from highest to lowest churn rate
    summary = summary.sort_values(
        by="Churn_Rate",
        ascending=False
    )

    return summary.reset_index()
