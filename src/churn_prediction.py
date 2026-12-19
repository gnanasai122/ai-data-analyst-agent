
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    confusion_matrix
)


# ----------------------------------------
# RISK CLASSIFICATION
# ----------------------------------------

def classify_risk(score):

    if score >= 70:
        return "High Risk"

    elif score >= 40:
        return "Medium Risk"

    else:
        return "Low Risk"


# ----------------------------------------
# CREATE PREPROCESSING AND ML PIPELINE
# ----------------------------------------

def create_churn_pipeline(X):

    numerical_columns = X.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_columns = X.select_dtypes(
        exclude=["number"]
    ).columns.tolist()

    if not numerical_columns and not categorical_columns:
        raise ValueError("No usable model features found.")

    # Numerical preprocessing with scaling
    numerical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler())
        ]
    )

    # Categorical preprocessing
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            (
                "encoder",
                OneHotEncoder(handle_unknown="ignore")
            )
        ]
    )

    # Combine preprocessing
    preprocessor = ColumnTransformer(
        transformers=[
            ("numerical", numerical_pipeline, numerical_columns),
            ("categorical", categorical_pipeline, categorical_columns)
        ]
    )

    # Logistic Regression model
    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            (
                "classifier",
                LogisticRegression(
                    max_iter=3000,
                    random_state=42
                )
            )
        ]
    )

    return model


# ----------------------------------------
# GENERATE CUSTOMER RISK SCORES
# ----------------------------------------

def generate_risk_report(model, X, customer_ids):

    probabilities = model.predict_proba(X)[:, 1]

    scored_customers = pd.DataFrame({
        "Customer_ID": customer_ids.values,
        "Churn_Risk_Score": probabilities * 100
    })

    scored_customers["Churn_Risk_Score"] = (
        scored_customers["Churn_Risk_Score"].round(2)
    )

    scored_customers["Risk_Category"] = (
        scored_customers["Churn_Risk_Score"]
        .apply(classify_risk)
    )

    scored_customers = scored_customers.sort_values(
        by="Churn_Risk_Score",
        ascending=False
    ).reset_index(drop=True)

    return scored_customers


# ----------------------------------------
# MAIN CHURN MODEL FUNCTION
# ----------------------------------------

def train_churn_model(df):

    # ----------------------------------------
    # DATA PREPARATION
    # ----------------------------------------

    if "Churn" not in df.columns:
        raise ValueError("Dataset must contain a Churn column.")

    data = df.copy()

    data["Churn"] = (
        data["Churn"]
        .astype(str)
        .str.strip()
        .str.lower()
        .map({"yes": 1, "no": 0})
    )

    data = data.dropna(subset=["Churn"]).copy()
    data["Churn"] = data["Churn"].astype(int)

    if data["Churn"].nunique() != 2:
        raise ValueError(
            "The dataset must contain both churn classes: Yes and No."
        )

    # Preserve customer identifiers
    if "customerID" in data.columns:
        customer_ids = data["customerID"].copy()
    else:
        customer_ids = pd.Series(
            data.index.astype(str),
            index=data.index
        )

    # Exclude target and customer ID from features
    X = data.drop(
        columns=["Churn", "customerID"],
        errors="ignore"
    )

    y = data["Churn"]

    # Convert numeric-looking columns into numeric values
    for column in X.columns:

        if X[column].dtype == "object":

            converted = pd.to_numeric(
                X[column],
                errors="coerce"
            )

            if converted.notna().sum() > 0:

                original_non_missing = X[column].notna().sum()

                if (
                    original_non_missing > 0
                    and converted.notna().sum() / original_non_missing >= 0.9
                ):
                    X[column] = converted

    # ----------------------------------------
    # TRAIN-TEST SPLIT
    # ----------------------------------------

    X_train, X_test, y_train, y_test, ids_train, ids_test = (
        train_test_split(
            X,
            y,
            customer_ids,
            test_size=0.20,
            random_state=42,
            stratify=y
        )
    )

    # ----------------------------------------
    # 1. MODEL EVALUATION
    # ----------------------------------------

    evaluation_model = create_churn_pipeline(X_train)

    evaluation_model.fit(X_train, y_train)

    predictions = evaluation_model.predict(X_test)

    probabilities = evaluation_model.predict_proba(X_test)[:, 1]

    # ----------------------------------------
    # MODEL PERFORMANCE METRICS
    # ----------------------------------------

    metrics = {
        "accuracy": round(
            accuracy_score(y_test, predictions), 4
        ),
        "precision": round(
            precision_score(
                y_test, predictions, zero_division=0
            ), 4
        ),
        "recall": round(
            recall_score(
                y_test, predictions, zero_division=0
            ), 4
        ),
        "f1_score": round(
            f1_score(
                y_test, predictions, zero_division=0
            ), 4
        ),
        "roc_auc": round(
            roc_auc_score(y_test, probabilities), 4
        ),
        "confusion_matrix": confusion_matrix(
            y_test, predictions
        ).tolist()
    }

    # ----------------------------------------
    # TEST-SET CUSTOMER RISK REPORT
    # ----------------------------------------

    scored_customers = pd.DataFrame({
        "Customer_ID": ids_test.values,
        "Actual_Churn": y_test.values,
        "Churn_Risk_Score": probabilities * 100
    })

    scored_customers["Churn_Risk_Score"] = (
        scored_customers["Churn_Risk_Score"].round(2)
    )

    scored_customers["Risk_Category"] = (
        scored_customers["Churn_Risk_Score"]
        .apply(classify_risk)
    )

    scored_customers = scored_customers.sort_values(
        by="Churn_Risk_Score",
        ascending=False
    ).reset_index(drop=True)

    # ----------------------------------------
    # 2. FULL-DATASET MODEL TRAINING
    # ----------------------------------------

    full_data_model = create_churn_pipeline(X)

    full_data_model.fit(X, y)

    # ----------------------------------------
    # FULL-DATASET CUSTOMER RISK REPORT
    # ----------------------------------------

    all_customers_scored = generate_risk_report(
        full_data_model,
        X,
        customer_ids
    )

    # ----------------------------------------
    # RETURN RESULTS
    # ----------------------------------------

    return {
        # Existing dashboard outputs
        "model": evaluation_model,
        "metrics": metrics,
        "scored_customers": scored_customers,

        # Full-dataset outputs
        "full_data_model": full_data_model,
        "all_customers_scored": all_customers_scored
    }
