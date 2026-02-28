import pandas as pd

# 1️ Create the Series with missing values
grades = pd.Series([95, None, 82, 65, None, 89, 44])

# 2️ Identify missing values
missing_values = grades.isnull()

# 3️ Fill missing values with 0
filled_grades = grades.fillna(0)

# 4️ Apply boolean mask to filter scores greater than 60
filtered_grades = filled_grades[filled_grades > 60]

# 5️ Output results
print("Original Grades:\n")
print(grades)