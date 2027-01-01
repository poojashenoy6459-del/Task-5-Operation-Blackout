import numpy as np
import matplotlib.pyplot as plt

# Load the encoded array
data = np.load("operation_blackout_encoded_array.npy")

# Display the original array
print("Original Array:")
print(data)

# Check array information
print("Array Shape:", data.shape)
print("Array Size:", data.size)

# Find dimensions for square matrix
n = int(np.sqrt(data.size))

if n * n == data.size:
    matrix = data.reshape(n, n)
    print("Reshaped Matrix:")
    print(matrix)
else:
    print("Array cannot be reshaped into a square matrix.")
plt.figure(figsize=(8, 8))

plt.imshow(matrix, cmap="gray", interpolation="nearest")

plt.title("Operation Blackout")
plt.axis("off")

plt.show()
horizontal_matrix = np.fliplr(matrix)

plt.imshow(horizontal_matrix, cmap="gray", interpolation="nearest")
plt.title("Decoded Message: HI")
plt.axis("off")
horizontal_matrix = np.fliplr(np.rot90(matrix, k=1))
plt.imshow(horizontal_matrix, cmap="gray", interpolation="nearest")
plt.title("Decoded Message: HI")
plt.axis("off")
plt.show()