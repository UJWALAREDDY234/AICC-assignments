import pandas as pd

# Step 1: Create / Load Dataset (sample dataset)
data = pd.DataFrame({
    'Name': ['A', 'B', 'C', 'D', 'E'],
    'Age': [20, 21, None, 23, 22],
    'Marks': [85, 90, 78, None, 88],
    'Attendance': [80, 85, 90, 75, None]
})

# Step 2: Display top rows
print("Top Rows:\n")
print(data.head())

# Step 3: Find column with highest average value
numeric_data = data.select_dtypes(include='number')
highest_col = numeric_data.mean().idxmax()

print("\nColumn with highest average value:", highest_col)

# Step 4: Count missing values
print("\nMissing Values in Each Column:\n")
print(data.isnull().sum())

# Step 5: Basic statistics (optional)
print("\nSummary Statistics:\n")
print(data.describe())