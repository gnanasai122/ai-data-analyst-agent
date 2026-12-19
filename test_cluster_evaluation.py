
import pandas as pd

from sklearn.cluster import KMeans
from sklearn.impute import SimpleImputer
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler


DATA_PATH = r"C:\Users\hp\Downloads\WA_Fn-UseC_-Telco-Customer-Churn.csv"

# Load dataset
df = pd.read_csv(DATA_PATH)

# Select clustering features
features = [
    "tenure",
    "MonthlyCharges",
    "TotalCharges"
]

X = df[features].copy()

# Convert columns to numeric
for column in features:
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

# Evaluate different cluster counts
results = []

for k in range(2, 9):

    model = KMeans(
        n_clusters=k,
        random_state=42,
        n_init=10
    )

    labels = model.fit_predict(X_scaled)

    score = silhouette_score(
        X_scaled,
        labels
    )

    results.append({
        "Number_of_Clusters": k,
        "Silhouette_Score": round(score, 4)
    })

# Display results
evaluation_df = pd.DataFrame(results)

print("\nCLUSTER EVALUATION RESULTS")
print(evaluation_df.to_string(index=False))

# Identify the highest silhouette score
best_result = evaluation_df.loc[
    evaluation_df["Silhouette_Score"].idxmax()
]

print("\nBEST CLUSTER COUNT:")
print(best_result.to_string())
