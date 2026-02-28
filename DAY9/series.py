import pandas as pd 
df = pd.read_excel('Student_Performance_Dataset.xlsx')
print(df)

# Accessing a single column as Series
math_scores = df['MathScore']
print("Math Scores (Series):")
print(math_scores)

subset = df [['Name','MathScore','ScienceScore']]
print("Selected Columns")
print(subset)

#check datatype of the column

print("Data Frame Type:",type(df))
print("Series type:",type(math_scores))

import pandas as pd 
S = pd.Series([10,20,30,40])
print(S)

#custom index

marks = pd.Series([85,90,78,93], index=['Math', 'Science', 'English', 'History'])
print(marks)

print(marks.iloc[0])

print(marks['Science'])

print(marks[1:3])

print(marks[['Math', 'Science']])

print(marks[marks > 80])

print(marks.mean())

print(marks.describe())

# SLICING - Using iloc to slice first 5 rows (position-based slicing)
print("First 5 records (Position-based Slicing using iloc):")
print(df.iloc[1:5])

print(df.iloc[0:2, 0:2])  # Rows 0–2, Columns 0–1

print(df.iloc[2, 1])  # Row 2, Column 1

# Example: Selecting first 5 rows (assuming labels are 0 to N)
print("First 5 records (Label-based Slicing using loc):")
print(df.loc[0:4])

# Access the row where Name is 'Meena'
meena_row = df.loc[df['Name'] == 'Meena']
print(meena_row)


