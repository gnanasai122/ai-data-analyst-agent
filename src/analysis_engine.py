
import pandas as pd


def execute_analysis(df, plan):
    """
    Execute a validated analysis plan using Pandas.
    Gemini never executes Python code or calculations.
    """

    action = plan.get("action")
    column = plan.get("column")
    group_by = plan.get("group_by")
    aggregation = plan.get("aggregation")

    # -----------------------------------
    # 1. Total number of rows
    # -----------------------------------
    if action == "row_count":
        return {
            "result": int(len(df)),
            "description": "Total number of rows"
        }

    # -----------------------------------
    # 2. List dataset columns
    # -----------------------------------
    elif action == "column_list":
        return {
            "result": df.columns.tolist(),
            "description": "Dataset columns"
        }

    # -----------------------------------
    # 3. Missing values
    # -----------------------------------
    elif action == "missing_values":
        if column:
            if column not in df.columns:
                raise ValueError("Column not found.")

            result = int(df[column].isna().sum())

        else:
            result = int(df.isna().sum().sum())

        return {
            "result": result,
            "description": "Missing values"
        }

    # -----------------------------------
    # 4. Duplicate rows
    # -----------------------------------
    elif action == "duplicate_count":
        return {
            "result": int(df.duplicated().sum()),
            "description": "Duplicate rows"
        }

    # -----------------------------------
    # 5. Numerical aggregation
    # -----------------------------------
    elif action in ["mean", "median", "sum", "min", "max"]:

        if column not in df.columns:
            raise ValueError("Column not found.")

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError("Selected column is not numerical.")

        operations = {
            "mean": df[column].mean,
            "median": df[column].median,
            "sum": df[column].sum,
            "min": df[column].min,
            "max": df[column].max
        }

        result = operations[action]()

        return {
            "result": float(result),
            "description": f"{action.title()} of {column}"
        }

    # -----------------------------------
    # 6. Value counts
    # -----------------------------------
    elif action == "value_counts":

        if column not in df.columns:
            raise ValueError("Column not found.")

        result = (
            df[column]
            .value_counts(dropna=False)
            .to_dict()
        )

        return {
            "result": result,
            "description": f"Value counts for {column}"
        }

    # -----------------------------------
    # 7. Group-by aggregation
    # -----------------------------------
    elif action == "group_aggregate":

        if column not in df.columns:
            raise ValueError("Numerical column not found.")

        if group_by not in df.columns:
            raise ValueError("Grouping column not found.")

        if not pd.api.types.is_numeric_dtype(df[column]):
            raise ValueError("Aggregation column must be numerical.")

        allowed_aggregations = ["mean", "sum", "count"]

        if aggregation not in allowed_aggregations:
            raise ValueError("Unsupported aggregation.")

        grouped = (
            df.groupby(group_by, dropna=False)[column]
            .agg(aggregation)
            .reset_index()
        )

        return {
            "result": grouped.to_dict(orient="records"),
            "description": (
                f"{aggregation.title()} of {column} "
                f"grouped by {group_by}"
            )
        }

    # -----------------------------------
    # 8. Correlation
    # -----------------------------------
    elif action == "correlation":

        numeric_df = df.select_dtypes(include="number")

        if numeric_df.shape[1] < 2:
            raise ValueError(
                "At least two numerical columns are required."
            )

        return {
            "result": numeric_df.corr().round(3).to_dict(),
            "description": "Numerical column correlations"
        }

    else:
        raise ValueError("Unsupported analysis operation.")
