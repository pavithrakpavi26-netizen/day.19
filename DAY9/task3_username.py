import pandas as pd

# 1️ Create the Series
usernames = pd.Series([' pavithra ', 'sneha', ' preeti ', 'sanjana'])

# 2️ Remove leading/trailing whitespace
cleaned = usernames.str.strip()

# 3️ Convert all names to lowercase
cleaned = cleaned.str.lower()

# 4️ Check which names contain the letter 'a'
contains_a = cleaned.str.contains('a')

# 5️ Output results
print("Cleaned Usernames:\n")
print(cleaned)