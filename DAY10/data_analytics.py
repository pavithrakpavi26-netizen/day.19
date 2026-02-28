import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("students.csv")

# 1️ Detect Missing Values

score_columns = [
    "Math_Score",
    "Science_Score",
    "English_Score",
    "Attendance_Percentage"
]
missing_before = df[score_columns].isna().sum()

# 2️ Replace Missing Values with Subject-wise Mean
# (Vectorized + Lambda)

df[score_columns] = df[score_columns].apply(
    lambda col: col.fillna(col.mean())
)

# 3️ Standardize Student Names
# (String Operations)

df["Name"] = (
    df["Name"]
    .astype(str)
    .str.strip()
    .str.lower()
    .str.title()
)

# 4️ Remove Duplicate Student Records

duplicates_removed = df.duplicated(subset="Student_ID").sum()
df = df.drop_duplicates(subset="Student_ID", keep="first")

# 5 Missing Values After Cleaning

missing_after = df[score_columns].isna().sum()

summary = pd.DataFrame({
    "Missing_Before": missing_before,
    "Missing_After": missing_after
})

# OUTPUT
print("\n--- Cleaned Dataset ---")
print(df)

print("\n--- Missing Value Handling Summary ---")
print(summary)

print("\nDuplicates Removed:", duplicates_removed)