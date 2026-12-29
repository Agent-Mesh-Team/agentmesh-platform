from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent




# Find the downloaded CSV file
dataset_folder = BASE_DIR / "manual_dataset"

file = dataset_folder / "nlbse23-issue-classification-train.csv"

# Read the first 10,000 records
df = pd.read_csv(file, nrows=10000)

# Display first five records
print(df.head())

# Display rows and columns
print(df.shape)

# Display column names
print(df.columns.tolist())

# Find missing values
print(df.isnull().sum())

# Count duplicate records
print(df.duplicated().sum())

# Count different labels
print(df["labels"].value_counts())
# Keep required columns
df = df[["title", "labels"]].copy()

# Remove missing values
df = df.dropna()

# Convert text to lowercase
df["title"] = df["title"].str.lower().str.strip()
df["labels"] = df["labels"].str.lower().str.strip()

# Remove empty titles
df = df[df["title"] != ""]

# Remove duplicate titles
df = df.drop_duplicates(subset=["title"])

# Keep supported categories
categories = [
    "bug",
    "feature",
    "question",
    "documentation"
]

df = df[df["labels"].isin(categories)]

print("Cleaned dataset")
print(df.shape)

print(df["labels"].value_counts())
percentage = df["labels"].value_counts(normalize=True) * 100

print(percentage.round(2))
output_file = BASE_DIR / "manual_dataset" / "cleaned_issues.csv"

df.to_csv(
    output_file,
    index=False,
    header=False
)

print("Dataset saved successfully")

