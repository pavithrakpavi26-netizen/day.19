# 1️ Import Libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# 2️ Load Dataset
df = pd.read_csv("housing_data.csv")

print(df.head())

# 1. Scatter Plot (Numerical vs Numerical)

plt.figure(figsize=(10,9))
sns.scatterplot(x='Area_sqft', y='Price', data=df)
plt.title("Area vs Price")
plt.xlabel("Area (Square Feet)")
plt.ylabel("Price")
plt.show()

#2. Boxplot (Categorical vs Numerical)
plt.figure(figsize=(20,7))
sns.boxplot(x='City', y='Price', data=df)
plt.title("City vs Price Distribution")
plt.xticks(rotation=45)
plt.show()