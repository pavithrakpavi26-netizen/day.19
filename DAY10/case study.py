import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("students.csv")

# Ensure Risk_Score & Risk_Level exist
# (Only needed if not already created)


df["Average_Score"] = df[
    ["Math_Score", "Science_Score", "English_Score"]
].mean(axis=1)

df["Low_Marks"] = (df["Average_Score"] < 50).astype(int)
df["Low_Attendance"] = (df["Attendance_Percentage"] < 75).astype(int)
df["Low_Study"] = (df["Study_Hours_per_Week"] < 10).astype(int)

df["Low_Parent_Edu"] = (
    df["Parent_Education_Level"]
    .str.strip()
    .str.lower()
    .apply(lambda x: 1 if x == "below high school" else 0)
)

df["Risk_Score"] = (
      df["Low_Marks"] * 40
    + df["Low_Attendance"] * 30
    + df["Low_Study"] * 20
    + df["Low_Parent_Edu"] * 10
)

df["Risk_Level"] = np.select(
    [
        df["Risk_Score"] <= 30,
        df["Risk_Score"].between(31, 60),
        df["Risk_Score"] >= 61
    ],
    [
        "Low Risk",
        "Medium Risk",
        "High Risk"
    ],
    default="Low Risk"
)


# 1️ Which Subject Contributes Most to Failures?


failed_students = df[df["Final_Result"].str.lower() == "fail"]

subject_failure_means = failed_students[
    ["Math_Score", "Science_Score", "English_Score"]
].mean()

worst_subject = subject_failure_means.idxmin()


# 2️ Are Low Attendance Students Always Failing?


low_attendance = df[df["Attendance_Percentage"] < 75]
attendance_vs_result = low_attendance["Final_Result"].value_counts()


# 3️ Any High-Risk Student Who Still Passed?


high_risk_passed = df[
    (df["Risk_Level"] == "High Risk") &
    (df["Final_Result"].str.lower() == "pass")
]

# 4️ Average Study Hours of High Risk Students

avg_study_high_risk = df[df["Risk_Level"] == "High Risk"][
    "Study_Hours_per_Week"
].mean()


# 5️ Correlation Matrix + Top 2 Relationships

numeric_cols = [
    "Math_Score",
    "Science_Score",
    "English_Score",
    "Attendance_Percentage",
    "Study_Hours_per_Week",
    "Risk_Score"
]

correlation_matrix = df[numeric_cols].corr()

corr_unstacked = correlation_matrix.abs().unstack()
corr_unstacked = corr_unstacked[corr_unstacked < 1]
top_relationships = corr_unstacked.sort_values(ascending=False).drop_duplicates().head(2)


# OUTPUT SECTION


print("\n--- Subject Contributing Most to Failures ---")
print(worst_subject)

print("\n--- Low Attendance vs Final Result ---")
print(attendance_vs_result)

print("\n--- High Risk but Passed Students ---")
print(high_risk_passed[["Student_ID", "Name", "Risk_Score"]])

print("\n--- Average Study Hours (High Risk Students) ---")
print(avg_study_high_risk)

print("\n--- Correlation Matrix ---")
print(correlation_matrix)

print("\n--- Top 2 Strongest Relationships ---")
print(top_relationships)