
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


# ------------------------------------------------
# CUSTOMER SEGMENTATION
# ------------------------------------------------

def train_customer_segmentation(df, n_clusters=4):

    # Work on a copy to avoid modifying the original dataset
    data = df.copy()

    # Features used for clustering
    feature_columns = [
        "tenure",
        "MonthlyCharges",
        "TotalCharges"
    ]

    # Validate required columns
    missing_columns = [
        col for col in feature_columns if col not in data.columns
    ]

    if missing_columns:
        raise ValueError(
            f"Missing required columns: {missing_columns}"
        )

    if len(data) <= n_clusters:
        raise ValueError(
            "Number of customers must be greater than the number of clusters."
        )

    # Preserve customer IDs
    if "customerID" in data.columns:
        customer_ids = data["customerID"].astype(str)
    else:
        customer_ids = pd.Series(
            data.index.astype(str),
            index=data.index
        )

    # Convert features to numeric
    X = data[feature_columns].copy()

    for column in feature_columns:
        X[column] = pd.to_numeric(
            X[column],
            errors="coerce"
        )

    # Handle missing values
    imputer = SimpleImputer(strategy="median")
    X_imputed = imputer.fit_transform(X)

    # Scale features
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X_imputed)

    # Apply K-Means
    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    cluster_labels = model.fit_predict(X_scaled)

    # Create customer-level segmentation report
    segmented_customers = pd.DataFrame({
        "Customer_ID": customer_ids.values,
        "Tenure": X_imputed[:, 0],
        "MonthlyCharges": X_imputed[:, 1],
        "TotalCharges": X_imputed[:, 2],
        "Cluster": cluster_labels
    })

    segmented_customers["Segment"] = (
        "Segment " + (segmented_customers["Cluster"] + 1).astype(str)
    )

    # Generate cluster summary
    cluster_summary = (
        segmented_customers
        .groupby(["Cluster", "Segment"])
        .agg(
            Customer_Count=("Customer_ID", "count"),
            Average_Tenure=("Tenure", "mean"),
            Average_Monthly_Charges=("MonthlyCharges", "mean"),
            Average_Total_Charges=("TotalCharges", "mean")
        )
        .reset_index()
        .sort_values("Cluster")
    )

    # Calculate silhouette score
    score = silhouette_score(X_scaled, cluster_labels)

    return {
        "model": model,
        "segmented_customers": segmented_customers,
        "cluster_summary": cluster_summary,
        "silhouette_score": score,
        "n_clusters": n_clusters
    }
