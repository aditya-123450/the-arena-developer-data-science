# ================================
# COMPLETE DATA ANALYSIS REPORT
# Using Pandas + Matplotlib
# ================================

import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

# -------------------------------
# 1️⃣ CREATE & LOAD DATA
# -------------------------------

data = {
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery"],
    "Sales": [50000, 30000, 20000, 55000, np.nan, 25000],
    "Month": ["Jan", "Feb", "Mar", "Apr", "May", "Jun"],
    "Temperature": [15, 18, 25, 30, 35, 32],
    "Expense": ["Rent", "Food", "Transport", "Utilities", "Entertainment", "Others"],
    "Amount": [15000, 8000, 3000, 4000, 2000, 1000]
}

df = pd.DataFrame(data)

print("Initial Data:")
print(df)

# -------------------------------
# 2️⃣ DATA CLEANING
# -------------------------------

# Fill missing sales with mean
df["Sales"].fillna(df["Sales"].mean(), inplace=True)

print("\nCleaned Data:")
print(df)

# -------------------------------
# 3️⃣ DATA ANALYSIS
# -------------------------------

avg_sales = df.groupby("Category")["Sales"].mean()
max_temp = df["Temperature"].max()
min_temp = df["Temperature"].min()

print("\nANALYSIS REPORT")
print("----------------")
print("Average Sales by Category:")
print(avg_sales)
print("Highest Temperature:", max_temp)
print("Lowest Temperature:", min_temp)

# -------------------------------
# 4️⃣ BAR CHART – Sales by Category
# -------------------------------

avg_sales.plot(kind="bar")
plt.title("Average Sales by Product Category")
plt.xlabel("Product Category")
plt.ylabel("Sales Amount")
plt.tight_layout()
plt.show()

# -------------------------------
# 5️⃣ LINE CHART – Monthly Temperature
# -------------------------------

plt.plot(df["Month"], df["Temperature"], marker='o')
plt.title("Monthly Temperature Changes")
plt.xlabel("Month")
plt.ylabel("Temperature (°C)")
plt.grid(True)
plt.tight_layout()
plt.show()

# -------------------------------
# 6️⃣ PIE CHART – Expense Distribution
# -------------------------------

plt.pie(df["Amount"], labels=df["Expense"], autopct="%1.1f%%", startangle=90)
plt.title("Monthly Expense Distribution")
plt.tight_layout()
plt.show()

# -------------------------------
# 7️⃣ FINAL REPORT SUMMARY
# -------------------------------

print("\nFINAL SUMMARY")
print("-------------")
print("Total Categories:", df["Category"].nunique())
print("Total Sales:", df["Sales"].sum())
print("Average Temperature:", df["Temperature"].mean())
print("Total Expenses:", df["Amount"].sum())
