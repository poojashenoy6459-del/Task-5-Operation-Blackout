# Task-5-Operation-Blackout

#**🔍Operation Blackout – Decoding the Hidden Message**
The objective of this task was to decode a hidden message stored in a NumPy array using **Python, NumPy and Matplotlib**.
The encoded data initially appeared as a sequence of numbers. By applying different array transformations and visualizing the results, I successfully uncovered the hidden message.

## ⚙️ Implementation
The task was completed through the following steps:
1. **Loading the Data:** Loaded the encoded `.npy` file using `np.load()`.
2. **Exploring the Array:** Checked the array's shape and size.
3. **Reshaping:** Converted the one-dimensional array into a 64 × 64 square matrix using `reshape()`.
4. **Applying Transformations:** Experimented with transposing, reversing and rotating the matrix to identify the correct arrangement.
5. **Visualization:** Used Matplotlib's `imshow()` function to visualize the transformed matrix.

## 🎯 Final Result
**Decoded Message: HI LOL**
