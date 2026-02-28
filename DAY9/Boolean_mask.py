import pandas as pd

import series 
marks = pd.Series([78,85,92,60,88] ,index=['a','b','c','d','e'])
print(marks)

# apply boolean mask to filter the marks greater than or equal to 80
mask = marks>=80
print(mask)

# apply condition is true are kept
filtered_marks = marks[mask]
print (filtered_marks)

print (marks[marks>=80])

print(marks[(marks >= 80) & (marks < 90)])

marks[marks >= 80] = 100
print(marks)

