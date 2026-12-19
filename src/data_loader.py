
import pandas as pd


def load_dataset(uploaded_file):
    """
    Load CSV or Excel files and perform basic data cleaning.
    """

    file_name = uploaded_file.name.lower()

    try:
        # -----------------------------------------
        # 1. LOAD DATASET
        # -----------------------------------------

        if file_name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)

        elif file_name.endswith((".xlsx", ".xls")):
            df = pd.read_excel(uploaded_file)

        else:
            raise ValueError(
                "Unsupported format. Please upload CSV or Excel."
            )

        if df.empty:
            raise ValueError("The uploaded dataset is empty.")

        # -----------------------------------------
        # 2. CLEAN COLUMN NAMES
        # -----------------------------------------

        df.columns = (
            df.columns.astype(str).str.strip()
        )

        # -----------------------------------------
        # 3. CLEAN TEXT COLUMNS
        # -----------------------------------------

        for column in df.columns:

            if df[column].dtype == "object":

                # Remove leading and trailing spaces
                df[column] = df[column].str.strip()

                # Replace empty strings with missing values
                df[column] = df[column].replace(
                    "", pd.NA
                )

        # -----------------------------------------
        # 4. CONVERT TOTALCHARGES TO NUMERIC
        # -----------------------------------------

        for column in df.columns:

            if column.lower() == "totalcharges":

                df[column] = pd.to_numeric(
                    df[column],
                    errors="coerce"
                )

        # -----------------------------------------
        # 5. AUTOMATIC NUMERIC COLUMN DETECTION
        # -----------------------------------------

        for column in df.columns:

            if df[column].dtype == "object":

                column_name = column.lower()

                # Skip identifiers and code columns
                if any(
                    word in column_name
                    for word in ["id", "code", "zip"]
                ):
                    continue

                converted = pd.to_numeric(
                    df[column],
                    errors="coerce"
                )

                valid_values = df[column].notna().sum()

                if (
                    valid_values > 0
                    and converted.notna().sum() == valid_values
                ):
                    df[column] = converted

        # -----------------------------------------
        # 6. RETURN CLEANED DATASET
        # -----------------------------------------

        return df

    except Exception as error:

        raise ValueError(
            f"Dataset loading failed: {error}"
        )
