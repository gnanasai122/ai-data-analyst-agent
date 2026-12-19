
import pandas as pd
from pathlib import Path

from src.question_answering import analyze_question
from src.business_insights import generate_business_insights


# ------------------------------------------------
# 1. FIND AND LOAD DATASET
# ------------------------------------------------

PROJECT_ROOT = Path(__file__).resolve().parent

DATASET_NAME = "WA_Fn-UseC_-Telco-Customer-Churn.csv"

# Search common locations
possible_paths = [
    PROJECT_ROOT / "data" / DATASET_NAME,
    PROJECT_ROOT / DATASET_NAME,
    Path.home() / "Downloads" / DATASET_NAME,
    Path.home() / "Desktop" / DATASET_NAME,
    Path.home() / "OneDrive" / "Desktop" / DATASET_NAME,
]

dataset_path = None

for path in possible_paths:

    if path.exists():
        dataset_path = path
        break


# If not found in common locations, search the project directory
if dataset_path is None:

    matches = list(
        PROJECT_ROOT.rglob(DATASET_NAME)
    )

    if matches:
        dataset_path = matches[0]


if dataset_path is None:

    raise FileNotFoundError(
        f"Dataset '{DATASET_NAME}' was not found.\n"
        "Place the CSV inside the project's data folder "
        "or update the dataset path in this script."
    )


print("Dataset found:", dataset_path)


# Load dataset
df = pd.read_csv(dataset_path)

print("\nDataset loaded successfully!")
print("Total rows:", len(df))
print("Total columns:", len(df.columns))


# ------------------------------------------------
# 2. ASK ANALYSIS QUESTION
# ------------------------------------------------

question = "How many customers churned?"

print("\n" + "=" * 50)
print("GENERATING ANALYSIS")
print("=" * 50)

answer = analyze_question(
    df,
    question
)


# ------------------------------------------------
# 3. DISPLAY ANALYSIS RESULT
# ------------------------------------------------

print("\nANALYSIS RESULT:")

print("Question:", answer["question"])
print("Description:", answer["description"])
print("Analysis Plan:", answer["plan"])

print("\nCalculated Result:")
print(answer["result"])


# ------------------------------------------------
# 4. GENERATE BUSINESS INSIGHTS
# ------------------------------------------------

print("\n" + "=" * 50)
print("GENERATING BUSINESS INSIGHTS")
print("=" * 50)

insights = generate_business_insights(
    df=df,
    question=answer["question"],
    plan=answer["plan"],
    result=answer["result"],
    description=answer["description"]
)


# ------------------------------------------------
# 5. DISPLAY BUSINESS INSIGHTS
# ------------------------------------------------

print("\n" + "=" * 50)
print("AI-GENERATED BUSINESS INSIGHTS")
print("=" * 50)

print(insights)

print("\n" + "=" * 50)
print("TEST COMPLETED SUCCESSFULLY")
print("=" * 50)
