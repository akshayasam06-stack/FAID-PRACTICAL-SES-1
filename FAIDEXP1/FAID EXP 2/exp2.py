import pandas as pd
import numpy as np

# Create sample dataset
data = {
    "Name": ["Sai", "Ravi", "Arjun", "Priya", "Sai"],
    "Age": [20, 21, np.nan, 22, 20],
    "Marks": [85, 70, 90, np.nan, 85],
    "Department": ["CSE", "ECE", "CSE", "IT", "CSE"]
}

df = pd.DataFrame(data)

# 1. Display dataset
print("Original Dataset:")
print(df)

# 2. Inspect dataset
print("\nDataset Information:")
print(df.info())

print("\nStatistical Summary:")
print(df.describe())

# 3. Handle missing values
df["Age"] = df["Age"].fillna(df["Age"].mean())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())

print("\nAfter Handling Missing Values:")
print(df)

# 4. Remove duplicates
df = df.drop_duplicates()

print("\nAfter Removing Duplicates:")
print(df)

# 5. Filter data
print("\nStudents with Marks above 80:")
print(df[df["Marks"] > 80])

# 6. Sort data
print("\nSorted by Marks:")
print(df.sort_values(by="Marks", ascending=False))

# 7. Group and aggregate
print("\nDepartment-wise Average Marks:")
print(df.groupby("Department")["Marks"].mean())

# 8. NumPy vectorised calculation
marks = np.array([85, 70, 90, 80])

print("\nNumPy Vectorised Calculation:")
print(marks * 2)

# 9. Python loop calculation
print("\nPython Loop Calculation:")
for mark in marks:
    print(mark * 2)

# 10. Save cleaned dataset
df.to_csv("cleaned_students.csv", index=False)

print("\nCleaned dataset saved successfully!")




