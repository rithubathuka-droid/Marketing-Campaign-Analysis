import pandas as pd
import tkinter as tk
from tkinter import filedialog

root = tk.Tk()
root.withdraw()

file_path = filedialog.askopenfilename(
    title="Select Marketing Campaign Cleaned CSV",
    filetypes=[("CSV Files", "*.csv")]
)

if file_path:
    df = pd.read_csv(file_path)

    print("CLEANED DATASET LOADED SUCCESSFULLY!")
    print("Dataset Shape:", df.shape)
    print(df.head())
else:
    print("No file selected.")
import matplotlib.pyplot as plt
import seaborn as sns

print("\nCUSTOMER AGE ANALYSIS")

print("Average Age:", df["Age"].mean())
print("Minimum Age:", df["Age"].min())
print("Maximum Age:", df["Age"].max())

plt.figure(figsize=(10, 5))

sns.histplot(df["Age"], bins=20, kde=True)

plt.title("Customer Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Customers")

plt.show()
print("\nAGE OUTLIER ANALYSIS")

print("Customers above 100:", (df["Age"] > 100).sum())

print("\nCustomers with age above 100:")
# Create a separate dataset for age analysis
age_df = df[df["Age"] <= 100].copy()

print("\nAGE DATA AFTER HANDLING OUTLIERS")

print("Original Customers:", len(df))
print("Customers Included:", len(age_df))
print("Customers Excluded:", len(df) - len(age_df))

print("New Average Age:", age_df["Age"].mean())
print("New Minimum Age:", age_df["Age"].min())
print("New Maximum Age:", age_df["Age"].max())
print(df[df["Age"] > 100][["ID", "Year_Birth", "Age"]])
print("\nCUSTOMER EDUCATION ANALYSIS")

print("\nEducation-wise Customer Count:")
print(df["Education"].value_counts())

plt.figure(figsize=(9, 5))

sns.countplot(data=df, x="Education")

plt.title("Customer Distribution by Education")
plt.xlabel("Education Level")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()
print("\nCUSTOMER MARITAL STATUS ANALYSIS")

print("\nMarital Status-wise Customer Count:")
print(df["Marital_Status"].value_counts())

plt.figure(figsize=(9, 5))

sns.countplot(data=df, x="Marital_Status")

plt.title("Customer Distribution by Marital Status")
plt.xlabel("Marital Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()
# CUSTOMER MARITAL STATUS ANALYSIS

print("\nCUSTOMER MARITAL STATUS ANALYSIS")

# Count customers by marital status
marital_counts = df["Marital_Status"].value_counts()

print("\nMarital Status-wise Customer Count:")
print(marital_counts)

# Calculate percentages
marital_percentage = df["Marital_Status"].value_counts(normalize=True) * 100

print("\nMarital Status Percentage:")
print(marital_percentage.round(2))

# Create bar chart
plt.figure(figsize=(10, 5))

sns.countplot(
    data=df,
    x="Marital_Status",
    order=df["Marital_Status"].value_counts().index
)

plt.title("Customer Distribution by Marital Status")
plt.xlabel("Marital Status")
plt.ylabel("Number of Customers")
plt.xticks(rotation=30)

plt.tight_layout()
plt.show()

# Display key insight
print("\nKEY INSIGHT:")
print("Most common marital status:", marital_counts.idxmax())
print("Number of customers:", marital_counts.max())


# ==========================================
# STEP 6 - CUSTOMER INCOME ANALYSIS
# ==========================================

print("\n========== CUSTOMER INCOME ANALYSIS ==========")

print("\nIncome Statistics:")
print(df["Income"].describe())

print("\nAverage Income:")
print(df["Income"].mean())

print("\nHighest Income:")
print(df["Income"].max())

print("\nLowest Income:")
print(df["Income"].min())

plt.figure(figsize=(10, 5))
sns.histplot(df["Income"].dropna(), bins=30, kde=True)
plt.title("Customer Income Distribution")
plt.xlabel("Income")
plt.ylabel("Number of Customers")
plt.tight_layout()
plt.show()


# ==========================================
# STEP 7 - CUSTOMER SPENDING BEHAVIOUR
# ==========================================

print("\n========== CUSTOMER SPENDING ANALYSIS ==========")

spending_columns = [
    "MntWines",
    "MntFruits",
    "MntMeatProducts",
    "MntFishProducts",
    "MntSweetProducts",
    "MntGoldProds"
]

spending_summary = df[spending_columns].sum().sort_values(
    ascending=False
)

print("\nTotal Spending by Product:")
print(spending_summary)

print("\nAverage Spending by Product:")
print(df[spending_columns].mean())

print("\nTotal Customer Spending:")
print(df[spending_columns].sum(axis=1).sum())

plt.figure(figsize=(10, 5))
spending_summary.plot(kind="bar")

plt.title("Customer Spending Behaviour")
plt.xlabel("Product Category")
plt.ylabel("Total Spending")
plt.xticks(rotation=45)
plt.tight_layout()
plt.show()


# ==========================================
# STEP 8 - PRODUCT PREFERENCE ANALYSIS
# ==========================================

print("\n========== PRODUCT PREFERENCE ANALYSIS ==========")

product_preferences = df[spending_columns].sum().sort_values(
    ascending=False
)

print("\nMost Preferred Product Categories:")
print(product_preferences)

print("\nMost Purchased Product Category:")
print(product_preferences.idxmax())

print("\nLeast Purchased Product Category:")
print(product_preferences.idxmin())

plt.figure(figsize=(10, 5))

sns.barplot(
    x=product_preferences.values,
    y=product_preferences.index
)

plt.title("Product Preference Analysis")
plt.xlabel("Total Amount Spent")
plt.ylabel("Product Category")
plt.tight_layout()
plt.show()


# ==========================================
# STEP 9 - PURCHASE BEHAVIOUR ANALYSIS
# ==========================================

print("\n========== PURCHASE BEHAVIOUR ANALYSIS ==========")

purchase_columns = [
    "NumWebPurchases",
    "NumCatalogPurchases",
    "NumStorePurchases",
    "NumDealsPurchases"
]

purchase_summary = df[purchase_columns].sum().sort_values(
    ascending=False
)

print("\nPurchase Channel Summary:")
print(purchase_summary)

print("\nAverage Purchases:")
print(df[purchase_columns].mean())

print("\nMost Popular Purchase Channel:")
print(purchase_summary.idxmax())

print("\nLeast Popular Purchase Channel:")
print(purchase_summary.idxmin())

plt.figure(figsize=(10, 5))

purchase_summary.plot(kind="bar")

plt.title("Customer Purchase Channel Analysis")
plt.xlabel("Purchase Channel")
plt.ylabel("Total Purchases")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# ==========================================
# STEP 10 - CAMPAIGN RESPONSE ANALYSIS
# ==========================================

print("\n========== CAMPAIGN RESPONSE ANALYSIS ==========")

campaign_columns = [
    "AcceptedCmp1",
    "AcceptedCmp2",
    "AcceptedCmp3",
    "AcceptedCmp4",
    "AcceptedCmp5",
    "Response"
]

campaign_summary = df[campaign_columns].sum()

print("\nCampaign-wise Accepted Customers:")
print(campaign_summary)

campaign_rate = (campaign_summary / len(df)) * 100

print("\nCampaign Acceptance Rate (%):")
print(campaign_rate)

print("\nMost Successful Campaign:")
print(campaign_rate.idxmax())

print("\nLeast Successful Campaign:")
print(campaign_rate.idxmin())

plt.figure(figsize=(10, 5))

campaign_rate.plot(kind="bar")

plt.title("Marketing Campaign Acceptance Rate")
plt.xlabel("Campaign")
plt.ylabel("Acceptance Rate (%)")
plt.xticks(rotation=30)
plt.tight_layout()
plt.show()


# ==========================================
# STEP 11 - CUSTOMER RESPONSE DISTRIBUTION
# ==========================================

print("\n========== CUSTOMER RESPONSE ANALYSIS ==========")

response_count = df["Response"].value_counts()

print("\nCustomer Campaign Response:")
print(response_count)

response_percentage = df["Response"].value_counts(normalize=True) * 100

print("\nCustomer Response Percentage:")
print(response_percentage)

plt.figure(figsize=(7, 5))

response_count.plot(kind="pie", autopct="%1.1f%%")

plt.title("Customer Marketing Campaign Response")
plt.ylabel("")
plt.tight_layout()
plt.show()


# ==========================================
# FINAL COMPLETION
# ==========================================

print("\n======================================")
print("MARKETING CAMPAIGN ANALYSIS COMPLETED!")
print("======================================")
