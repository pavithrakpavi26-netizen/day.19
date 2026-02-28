import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(123)   # Different seed for new random values

# 1️ Normal Distribution (Human Heights)
heights = np.random.normal(
    loc=165,   # New mean height
    scale=12,  # More spread
    size=1200  # Different sample size
)

# 2️ Right-Skewed Distribution (Household Income)
incomes = np.random.exponential(
    scale=75000,  # Higher income scale
    size=1200
)

# 3️ Left-Skewed Distribution (Easy Exam Scores)
scores = 95 - np.random.exponential(
    scale=8,   # Slight skew
    size=1200
)

# Convert to DataFrame
df = pd.DataFrame({
    "Heights": heights,
    "Incomes": incomes,
    "Scores": scores
})


# Plotting Histograms + KDE

plt.figure(figsize=(12,5))

plt.subplot(1,3,1)
sns.histplot(df["Heights"], kde=True)
plt.title("Normal Distribution (Heights)")

plt.subplot(1,3,2)
sns.histplot(df["Incomes"], kde=True)
plt.title("Right-Skewed (Income)")

plt.subplot(1,3,3)
sns.histplot(df["Scores"], kde=True)
plt.title("Left-Skewed (Scores)")

plt.tight_layout()
plt.show()


# Mean vs Median Comparison

for column in df.columns:
    mean = df[column].mean()
    median = df[column].median()

    print(f"{column} -> Mean: {round(mean,2)}, "
          f"Median: {round(median,2)}")

    if mean > median:
        print("→ Right-Skewed\n")
    elif mean < median:
        print("→ Left-Skewed\n")
    else:
        print("→ Normal Distribution\n")


