# 1️⃣ Install pandas library (run once in terminal)
# pip install pandas

import pandas as pd
import numpy as np

# 2️⃣ Create & save a simple dataset (student marks)
data = {
    "Name": ["Amit", "Riya", "Sohan", "Neha", "Rahul"],
    "Marks": [85, 90, np.nan, 78, 88],
    "Age": [22, 21, 23, np.nan, 22]
}

df = pd.DataFrame(data)
df.to_csv("students.csv", index=False)

# 3️⃣ Load the dataset
df = pd.read_csv("students.csv")

# Display first few rows
print(df.head())

# 4️⃣ Basic information
print("Rows & Columns:", df.shape)
print(df.info())

# 5️⃣ Check & handle missing values
print("Missing values:\n", df.isnull().sum())

# Fill missing values with column mean
df["Marks"].fillna(df["Marks"].mean(), inplace=True)
df["Age"].fillna(df["Age"].mean(), inplace=True)

# 6️⃣ Calculate average, highest, lowest values
print("Average Marks:", df["Marks"].mean())
print("Highest Marks:", df["Marks"].max())
print("Lowest Marks:", df["Marks"].min())

print("Average Age:", df["Age"].mean())
print("Highest Age:", df["Age"].max())
print("Lowest Age:", df["Age"].min())
