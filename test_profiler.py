import pandas as pd

from src.data_profiler import (
    profile_dataset,
    get_missing_values,
    get_statistical_summary
)

data = {
    "Customer": ["A", "B", "C", "D"],
    "Age": [25, 30, 35, 40],
    "Revenue": [1000, 1500, 2000, 2500],
    "City": ["Delhi", "Mumbai", "Delhi", None]
}

df = pd.DataFrame(data)

print("\nDATASET PROFILE")
print(profile_dataset(df))

print("\nMISSING VALUES")
print(get_missing_values(df))

print("\nSTATISTICAL SUMMARY")
print(get_statistical_summary(df))
