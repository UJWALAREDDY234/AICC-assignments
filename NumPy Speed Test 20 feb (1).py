# Assignment: NumPy Speed Test
# Compare Python lists vs NumPy arrays with 1M numbers

import time
import numpy as np

# Create 1 million numbers using Python list
start = time.time()
py_list = list(range(1_000_000))
py_result = [x * 2 for x in py_list]   # multiply each element by 2
end = time.time()
python_time = end - start

# Create 1 million numbers using NumPy array
start = time.time()
np_array = np.arange(1_000_000)
np_result = np_array * 2   # vectorized operation
end = time.time()
numpy_time = end - start

# Display execution times
print("=== Speed Comparison ===")
print(f"Python list time: {python_time:.6f} seconds")
print(f"NumPy array time: {numpy_time:.6f} seconds")

# Observations
print("\n=== Observations ===")
print("1. NumPy arrays perform operations faster due to vectorization.")
print("2. Python lists require loops, which increases execution time.")
print("3. NumPy is more efficient for large numerical computations.")