
# ==========================================
# MARKETING CAMPAIGN ANALYSIS
# Python Data Cleaning and Feature Engineering
# ==========================================

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import tkinter as tk
from tkinter import filedialog
import os

print("======================================")
print(" MARKETING CAMPAIGN ANALYSIS PROJECT")
print("======================================")


# STEP 1: LOAD DATASET

root = tk.Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Marketing Campaign Dataset",
    filetypes=[
        ("All Supported Files", "*.xlsx *.xls *.csv"),
        ("CSV Files", "*.csv"),
        ("Excel Files", "*.xlsx *.xls")
    ]

)

if not file_path:
    print("No file selected. Program stopped.")
    raise SystemExit

df = pd.read_csv(
    r"C:\Users\ritika yadav\document\Marketing_Campaign_Cleaned.csv"
)

print("\nDATASET LOADED SUCCESSFULLY!")


# STEP 2: DATASET OVERVIEW

print("\n========== DATASET OVERVIEW ==========")

print("\nFirst 5 Rows:")
print(df.head())

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nDataset Information:")
df.info()


# STEP 3: MISSING VALUE ANALYSIS

print("\n========== MISSING VALUE ANALYSIS ==========")

print("\nMissing Values in Each Column:")
print(df.isnull().sum())

print("\nTotal Missing Values:")
print(df.isnull().sum().sum())


# STEP 4: DUPLICATE CHECKING

print("\n========== DUPLICATE CHECKING ==========")

print("Total Duplicate Rows:", df.duplicated().sum())


# STEP 5: HANDLE MISSING VALUES

print("\n========== HANDLING MISSING VALUES ==========")

median_income = df['Income'].median()

df['Income'] = df['Income'].fillna(median_income)

print("Missing Income Values Replaced")
print("Median Income Used:", median_income)

print("Remaining Missing Values:", df.isnull().sum().sum())


# STEP 6: DATA TYPE CONVERSION

print("\n========== DATA TYPE CONVERSION ==========")

df['Dt_Customer'] = pd.to_datetime(
    df['Dt_Customer'],
    dayfirst=True,
    errors='coerce'
)

print("\nUpdated Data Types:")
print(df.dtypes)

print("\nDate Conversion Completed!")


# STEP 7: OUTLIER DETECTION

print("\n========== OUTLIER DETECTION ==========")

Q1 = df['Income'].quantile(0.25)
Q3 = df['Income'].quantile(0.75)

IQR = Q3 - Q1

lower_limit = Q1 - 1.5 * IQR
upper_limit = Q3 + 1.5 * IQR

outliers = df[
    (df['Income'] < lower_limit) |
    (df['Income'] > upper_limit)
]

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)

print("Lower Limit:", lower_limit)
print("Upper Limit:", upper_limit)

print("Total Income Outliers:", len(outliers))

print("Outliers are identified but not removed.")


# STEP 8: FEATURE ENGINEERING

print("\n========== FEATURE ENGINEERING ==========")

# Calculate Age
df['Age'] = 2026 - df['Year_Birth']

# Calculate Total Spending
df['Total_Spending'] = (
    df['MntWines'] +
    df['MntFruits'] +
    df['MntMeatProducts'] +
    df['MntFishProducts'] +
    df['MntSweetProducts'] +
    df['MntGoldProds']
)

# Calculate Total Purchases
df['Total_Purchases'] = (
    df['NumWebPurchases'] +
    df['NumCatalogPurchases'] +
    df['NumStorePurchases']
)

# Calculate Total Children
df['Total_Children'] = (
    df['Kidhome'] + df['Teenhome']
)

print("New Columns Created Successfully!")

print("\nNew Column Details:")
print(df[[
    'Age',
    'Total_Spending',
    'Total_Purchases',
    'Total_Children'
]].head())


# STEP 9: FINAL DATASET CHECK

print("\n========== FINAL DATASET CHECK ==========")

print("\nFinal Dataset Shape:")
print(df.shape)

print("\nFinal Missing Values:")
print(df.isnull().sum().sum())

print("\nFinal Duplicate Rows:")
print(df.duplicated().sum())


# STEP 10: SAVE CLEANED DATASET

folder = os.path.dirname(file_path)

output_path = os.path.join(
    folder,
    "Marketing_Campaign_Cleaned.csv"
)

df.to_csv(output_path, index=False)

print("\n======================================")
print(" PYTHON ANALYSIS COMPLETED SUCCESSFULLY!")
print("======================================")

print("\nCleaned Dataset Saved At:")
print(output_path)

print("\nTotal Customers:", len(df))

print("\nTotal Columns:", len(df.columns))

print("\nTotal Spending:", df['Total_Spending'].sum())

print("\nAverage Customer Spending:",
      df['Total_Spending'].mean())

print("\n======================================")
# STEP 5.1: CUSTOMER AGE ANALYSIS

print("\n========== CUSTOMER AGE ANALYSIS ==========")

print("Average Customer Age:", round(df['Age'].mean(), 2))
print("Youngest Customer:", df['Age'].min())
print("Oldest Customer:", df['Age'].max())

# Age Distribution Chart
plt.figure(figsize=(10, 5))

sns.histplot(df['Age'], bins=20, kde=True)

plt.title("Customer Age Distribution")
plt.xlabel("Customer Age")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()
# STEP 5.1: CUSTOMER AGE ANALYSIS

print("\n========== CUSTOMER AGE ANALYSIS ==========")

print("Average Customer Age:", round(df['Age'].mean(), 2))
print("Youngest Customer:", df['Age'].min())
print("Oldest Customer:", df['Age'].max())

# Age Distribution Chart
plt.figure(figsize=(10, 5))

sns.histplot(df['Age'], bins=20, kde=True)

plt.title("Customer Age Distribution")
plt.xlabel("Customer Age")
plt.ylabel("Number of Customers")

plt.tight_layout()
plt.show()
