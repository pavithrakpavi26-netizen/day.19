import pandas as pd
import numpy as np
import time

# Load Dataset

df = pd.read_csv("students.csv")


# Precompute Needed Columns


df["Average_Score"] = df[
    ["Math_Score", "Science_Score", "English_Score"]
].mean(axis=1)


# 1️ RISK CALCULATION USING LOOP


start_loop = time.time()

risk_scores_loop = []

for _, row in df.iterrows():
    low_marks = 1 if row["Average_Score"] < 50 else 0
    low_att = 1 if row["Attendance_Percentage"] < 75 else 0
    low_study = 1 if row["Study_Hours_per_Week"] < 10 else 0
    low_parent = 1 if str(row["Parent_Education_Level"]).strip().lower() == "below high school" else 0

    risk = (low_marks * 40) + (low_att * 30) + (low_study * 20) + (low_parent * 10)
    risk_scores_loop.append(risk)

df["Risk_Loop"] = risk_scores_loop

end_loop = time.time()
loop_time = end_loop - start_loop


# 2️ RISK CALCULATION USING VECTORIZATION


start_vector = time.time()

df["Low_Marks"] = (df["Average_Score"] < 50).astype(int)
df["Low_Attendance"] = (df["Attendance_Percentage"] < 75).astype(int)
df["Low_Study"] = (df["Study_Hours_per_Week"] < 10).astype(int)

df["Low_Parent_Edu"] = (
    df["Parent_Education_Level"]
    .str.strip()
    .str.lower()
    .apply(lambda x: 1 if x == "below high school" else 0)
)

df["Risk_Vectorized"] = (
      df["Low_Marks"] * 40
    + df["Low_Attendance"] * 30
    + df["Low_Study"] * 20
    + df["Low_Parent_Edu"] * 10
)

end_vector = time.time()
vector_time = end_vector - start_vector



# Performance Comparison


print("\n--- Execution Time Comparison ---")
print("Loop Time:", loop_time)
print("Vectorized Time:", vector_time)


# BONUS LEVEL


# Improvement Potential Formula
df["Improvement_Potential"] = (
    (100 - df["Average_Score"]) *
    df["Attendance_Percentage"] / 100
)

# Risk Level
df["Risk_Level"] = np.select(
    [
        df["Risk_Vectorized"] <= 30,
        df["Risk_Vectorized"].between(31, 60),
        df["Risk_Vectorized"] >= 61
    ],
    ["Low Risk", "Medium Risk", "High Risk"],
    default="Low Risk"
)

# Identify Strategic Students
high_potential_high_risk = df[
    (df["Improvement_Potential"] > 50) &
    (df["Risk_Level"] == "High Risk")
]

print("\n--- High Potential but High Risk Students ---")
print(high_potential_high_risk[
    ["Student_ID", "Name", "Average_Score",
     "Risk_Level", "Improvement_Potential"]
])