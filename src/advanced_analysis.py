
import pandas as pd


def compare_customer_segments(segmented_customers, all_customers_scored):
    """
    Combine customer segmentation and churn-risk predictions,
    then calculate business metrics for each customer segment.
    """

    required_segment_columns = {
        "Customer_ID",
        "Tenure",
        "MonthlyCharges",
        "TotalCharges",
        "Segment",
    }

    required_risk_columns = {
        "Customer_ID",
        "Churn_Risk_Score",
        "Risk_Category",
    }

    missing_segment = required_segment_columns - set(
        segmented_customers.columns
    )

    missing_risk = required_risk_columns - set(
        all_customers_scored.columns
    )

    if missing_segment:
        raise ValueError(
            f"Missing segmentation columns: {sorted(missing_segment)}"
        )

    if missing_risk:
        raise ValueError(
            f"Missing churn-risk columns: {sorted(missing_risk)}"
        )

    # Keep only required columns.
    segment_data = segmented_customers[
        [
            "Customer_ID",
            "Tenure",
            "MonthlyCharges",
            "TotalCharges",
            "Segment",
        ]
    ].copy()

    risk_data = all_customers_scored[
        [
            "Customer_ID",
            "Churn_Risk_Score",
            "Risk_Category",
        ]
    ].copy()

    # Normalize customer IDs.
    segment_data["Customer_ID"] = (
        segment_data["Customer_ID"].astype(str).str.strip()
    )

    risk_data["Customer_ID"] = (
        risk_data["Customer_ID"].astype(str).str.strip()
    )

    # Convert numeric columns.
    numeric_columns = [
        "Tenure",
        "MonthlyCharges",
        "TotalCharges",
    ]

    for column in numeric_columns:
        segment_data[column] = pd.to_numeric(
            segment_data[column],
            errors="coerce"
        )

    risk_data["Churn_Risk_Score"] = pd.to_numeric(
        risk_data["Churn_Risk_Score"],
        errors="coerce"
    )

    # Validate customer IDs.
    if segment_data["Customer_ID"].duplicated().any():
        raise ValueError(
            "Duplicate Customer_ID values found in segmentation data."
        )

    if risk_data["Customer_ID"].duplicated().any():
        raise ValueError(
            "Duplicate Customer_ID values found in churn-risk data."
        )

    # Merge segmentation and churn-risk data.
    combined = segment_data.merge(
        risk_data,
        on="Customer_ID",
        how="inner",
        validate="one_to_one"
    )

    if combined.empty:
        raise ValueError(
            "No matching customers found between segmentation "
            "and churn-risk results."
        )

    # Standardize risk category labels.
    combined["Risk_Category"] = (
        combined["Risk_Category"]
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace("_", " ", regex=False)
        .str.replace("-", " ", regex=False)
        .str.replace(r"\s+", " ", regex=True)
    )

    # Correctly identify high-risk customers.
    combined["Is_High_Risk"] = (
        combined["Risk_Category"] == "high risk"
    )

    # Calculate segment-level metrics.
    summary = (
        combined.groupby("Segment", dropna=False)
        .agg(
            Customer_Count=("Customer_ID", "nunique"),
            Average_Tenure=("Tenure", "mean"),
            Average_Monthly_Charges=("MonthlyCharges", "mean"),
            Total_Monthly_Charges=("MonthlyCharges", "sum"),
            Average_Total_Charges=("TotalCharges", "mean"),
            Average_Churn_Risk=("Churn_Risk_Score", "mean"),
            High_Risk_Customers=("Is_High_Risk", "sum"),
        )
        .reset_index()
    )

    # Calculate high-risk percentages.
    summary["High_Risk_Percentage"] = (
        summary["High_Risk_Customers"]
        / summary["Customer_Count"]
        * 100
    )

    # Round numerical values.
    numeric_summary_columns = [
        "Average_Tenure",
        "Average_Monthly_Charges",
        "Total_Monthly_Charges",
        "Average_Total_Charges",
        "Average_Churn_Risk",
        "High_Risk_Percentage",
    ]

    summary[numeric_summary_columns] = (
        summary[numeric_summary_columns].round(2)
    )

    # Sort by high-risk customer percentage.
    summary = summary.sort_values(
        "High_Risk_Percentage",
        ascending=False
    ).reset_index(drop=True)

    # Validate high-risk customer totals.
    total_high_risk = int(
        combined["Is_High_Risk"].sum()
    )

    segment_high_risk_total = int(
        summary["High_Risk_Customers"].sum()
    )

    if total_high_risk != segment_high_risk_total:
        raise ValueError(
            "High-risk customer count mismatch between "
            "combined data and segment summary."
        )

    return {
        "combined_customers": combined,
        "segment_comparison": summary,
        "matched_customer_count": len(combined),
        "total_high_risk_customers": total_high_risk,
    }
