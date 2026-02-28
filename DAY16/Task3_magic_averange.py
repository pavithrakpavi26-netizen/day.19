import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

np.random.seed(42)

# 1️ Create heavily right-skewed data (income-like)
original_data = np.random.exponential(scale=2, size=10000)

# 2️ Take 1000 samples of size 30 and compute means
sample_means = []

for _ in range(1000):
    sample = np.random.choice(original_data, size=30)
    sample_means.append(np.mean(sample))

sample_means = np.array(sample_means)

# 3️ Plot original distribution
plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
sns.histplot(original_data, kde=True)
plt.title("Original Data (Right-Skewed)")

# 4️ Plot distribution of sample means
plt.subplot(1,2,2)
sns.histplot(sample_means, kde=True)
plt.title("Distribution of Sample Means (CLT)")

plt.tight_layout()
plt.show()
