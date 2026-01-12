# Week 4: Complete Data Analysis & Visualization
# Project: E-commerce Sales Analysis

import pandas as pd
import matplotlib.pyplot as plt
import os

# -------------------------------
# STEP 1: Load Dataset
# -------------------------------
df = pd.read_csv("sales_data.csv")

print("Dataset loaded successfully\n")
print(df.head())

# -------------------------------
# STEP 2: Data Exploration
# -------------------------------
print("\nDataset Information:")
print(df.info())

print("\nMissing Values:")
print(df.isnull().sum())

# -------------------------------
# STEP 3: Data Cleaning
# -------------------------------
df = df.fillna(0)
df = df.drop_duplicates()

# -------------------------------
# STEP 4: Data Analysis
# -------------------------------
total_sales = df["Total_Sales"].sum()
average_sales = df["Total_Sales"].mean()
highest_sales = df["Total_Sales"].max()
lowest_sales = df["Total_Sales"].min()

product_sales = df.groupby("Product")["Total_Sales"].sum()
best_product = product_sales.idxmax()

print("\n📊 SALES ANALYSIS RESULT")
print("------------------------")
print("Total Sales:", total_sales)
print("Average Sales:", average_sales)
print("Highest Sales:", highest_sales)
print("Lowest Sales:", lowest_sales)
print("Best Selling Product:", best_product)

# -------------------------------
# STEP 5: Create folder for charts
# -------------------------------
if not os.path.exists("visualizations"):
    os.makedirs("visualizations")

# -------------------------------
# STEP 6: Bar Chart
# -------------------------------
plt.figure()
product_sales.plot(kind="bar")
plt.title("Sales by Product")
plt.xlabel("Product")
plt.ylabel("Total Sales")
plt.tight_layout()
plt.savefig("visualizations/sales_by_product.png")
plt.close()

# -------------------------------
# STEP 7: Pie Chart
# -------------------------------
plt.figure()
product_sales.plot(kind="pie", autopct="%1.1f%%")
plt.title("Sales Distribution by Product")
plt.ylabel("")
plt.tight_layout()
plt.savefig("visualizations/sales_distribution.png")
plt.close()

# -------------------------------
# STEP 8: Finish
# -------------------------------
print("\nCharts saved successfully in 'visualizations' folder")
print("Week 4 Project completed successfully ✅")
