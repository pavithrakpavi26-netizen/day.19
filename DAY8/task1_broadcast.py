import numpy as np

# Create a 5x3 array of random student scores (50–100)
scores = np.random.randint(50, 101, size=(5, 3))

# Calculate column-wise mean (mean score per subject)
subject_means = scores.mean(axis=0)

# Subtract the mean from original scores using broadcasting
centered_scores = scores - subject_means

# Output results
print("Original Scores:\n", scores)
print("\nSubject-wise Mean:\n", subject_means)
print("\nCentered Scores (After Normalization):\n", centered_scores)