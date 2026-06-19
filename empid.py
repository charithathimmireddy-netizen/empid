import pandas as pd
import numpy as np

df = pd.DataFrame({
    "EmpID": [1, 2, 3, 4, 5, 6, 7, 8],
    "Name": ["Asha", "Ravi", "Imran", "Divya", "Karan", "Meena", "Sahil", "Tara"],
    "Department": ["IT", "HR", "IT", "Finance", "IT", "HR", "Finance", "IT"],
    "Age": [25, 32, 28, 45, 23, 38, 29, 41],

    "Salary": [40000, 55000, 50000, 90000, 35000, 60000, 75000, 52000],
    "Experience": [2, 8, 4, 20, 1, 12, 9, 15]
})
print(df)
print("\nData Types:")
print(df.dtypes)

print("\nFirst 5 Rows:")
print(df.head())