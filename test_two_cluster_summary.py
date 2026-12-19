
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler


DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

features = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

# Convert original dataframe columns to numeric
for column in features:
    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )

# Prepare clustering data
X = df[features].copy()

# Handle missing values
imputer = SimpleImputer(strategy="median")
X_imputed = imputer.fit_transform(X)

# Scale features
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X_imputed)

# Train two-cluster model
model = KMeans(
    n_clusters=2,
    random_state=42,
    n_init=10
)

labels = model.fit_predict(X_scaled)

# Add cluster labels
df["Cluster"] = labels

# Generate cluster summary
summary = (
    df.groupby("Cluster")
    .agg(
        Customer_Count=("customerID", "count"),
        Average_Tenure=("tenure", "mean"),
        Average_Monthly_Charges=("MonthlyCharges", "mean"),
        Average_Total_Charges=("TotalCharges", "mean")
    )
    .reset_index()
)

print("\nTWO-CLUSTER CUSTOMER SUMMARY")

print(
    summary.round(2).to_string(index=False)
)

print("\nTOTAL CUSTOMERS:")
print(summary["Customer_Count"].sum())
