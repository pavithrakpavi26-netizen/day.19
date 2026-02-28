import pandas as pd 

data = pd.Series([10,None,30,None])
print(data)

print(data.isnull())
# return a boolean mask
# often used to filter out missing values

print(data[data.isnull()])
# filter only valid values


# replace missing values - fillna()
# with constants
print(data[data.notnull()])


print(data.fillna(0))

print(data.fillna(data.mean()))


