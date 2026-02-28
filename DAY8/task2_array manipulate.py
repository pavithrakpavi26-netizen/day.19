import numpy as np

# 1️ Create a 1D array with values 0 to 23
data = np.arange(24)

# 2️ Reshape into (5, 4, 3)
reshaped = data.reshape(4, 3, 2)

# 3️ Transpose to get shape (4, 2, 3)
transposed = reshaped.transpose(1, 2, 0)

# 4️ Output
print("Final Shape:", transposed.shape)
print("\nFinal Array:\n", transposed)