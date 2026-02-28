
# 1. Import Libraries
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 2. Load Dataset
# Replace with your file path
df = pd.read_csv("housing_data.csv")

# Preview data
print("First 5 rows:")
print(df.head())

# 3. Clean Column Names
df.columns = df.columns.str.strip()

print("\nColumn Names:")
print(df.columns)

# 4. Correlation Matrix
corr_matrix = df.corr(numeric_only=True)

print("\nCorrelation Matrix:")
print(corr_matrix)

# 5. Heatmap Visualization
plt.figure(figsize=(15,6))

sns.heatmap(
    corr_matrix,
    annot=True,        # show numbers
    cmap="coolwarm",  # color theme
    fmt=".2f",        # decimal format
    linewidths=0.6
)

plt.title("Correlation Matrix Heatmap")
plt.show()

# 6. Identify Highly Correlated Pairs (> 0.9)
print("\nHighly Correlated Feature Pairs (> 0.9):")

high_corr_pairs = []

for col1 in corr_matrix.columns:
    for col2 in corr_matrix.columns:
        if col1 != col2:
            corr_value = corr_matrix.loc[col1, col2]
            if abs(corr_value) > 0.9:
                high_corr_pairs.append((col1, col2, corr_value))

# Remove duplicates
seen = set()
for col1, col2, corr_value in high_corr_pairs:
    if (col2, col1) not in seen:
        print(f"{col1}  <-->  {col2}  =  {corr_value:.2f}")
        seen.add((col1, col2))

# 7. Boxplot for Outliers
# Change 'Price' to your main numerical column
main_column = "Price"

if main_column in df.columns:

    plt.figure(figsize=(19,50))

    sns.boxplot(x=df[main_column])

    plt.title(f"Boxplot of {main_column}")
    plt.show()

else:
    print(f"\nColumn '{main_column}' not found. Change column name.")
