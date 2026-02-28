import pandas as pd
import numpy as np


# 0️ Load Dataset (THIS WAS MISSING)


df = pd.read_csv("students.csv")   # Make sure file is in same folder


# 1️ Create Average Score


df["Average_Score"] = df[
    ["Math_Score", "Science_Score", "English_Score"]
].mean(axis=1)

# -----------------------------------
# 2️ Create Risk Condition Flags
# -----------------------------------

df["Low_Marks"] = (df["Average_Score"] < 50).astype(int)

df["Low_Attendance"] = (df["Attendance_Percentage"] < 75).astype(int)

df["Low_Study"] = (df["Study_Hours_per_Week"] < 10).astype(int)

df["Low_Parent_Edu"] = (
    df["Parent_Education_Level"]
    .str.strip()
    .str.lower()
    .apply(lambda x: 1 if x == "below high school" else 0)
)

# -----------------------------------
# 3️ Risk Score Formula (0–100 Scale)
# -----------------------------------

df["Risk_Score"] = (
      df["Low_Marks"] * 40
    + df["Low_Attendance"] * 30
    + df["Low_Study"] * 20
    + df["Low_Parent_Edu"] * 10
)

# -----------------------------------
# 4️ Risk Level Classification
# -----------------------------------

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

# -----------------------------------
# OUTPUT
# -----------------------------------

print("\n--- Student Risk Intelligence Output ---")
print(df[[
    "Student_ID",
    "Name",
    "Average_Score",
    "Risk_Score",
    "Risk_Level"
]])