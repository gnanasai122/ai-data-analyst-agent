
import pandas as pd


def profile_dataset(df):

    profile = {
        "rows": df.shape[0],
        "columns": df.shape[1],
        "missing_values": int(df.isnull().sum().sum()),
        "duplicate_rows": int(df.duplicated().sum()),

        "numerical_columns": df.select_dtypes(
            include="number"
        ).columns.tolist(),

        "categorical_columns": df.select_dtypes(
            include=["object", "category", "bool"]
        ).columns.tolist()
    }

    return profile


def get_missing_values(df):

    missing = pd.DataFrame({
        "Column": df.columns,
        "Missing Values": df.isnull().sum().values,
        "Missing Percentage": (
            df.isnull().mean().values * 100
        ).round(2)
    })

    return missing.sort_values(
        by="Missing Values",
        ascending=False
    )


def get_statistical_summary(df):

    return df.describe(include="all").T
