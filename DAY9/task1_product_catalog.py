import pandas as pd

# 1️ Create a Pandas Series with custom labels
products = pd.Series(
    [900, 350, 600],
    index=['Laptop', 'Mouse', 'Keyboard']
)

# 2️ Access the price of 'Laptop' using label-based indexing
laptop_price = products['Laptop']   # or products.loc['Laptop']

# 3️ Slice the first two products using positional indexing
first_two = products.iloc[:2]

# 4️ Output results
print("Full Product Catalog:\n")
print(products)