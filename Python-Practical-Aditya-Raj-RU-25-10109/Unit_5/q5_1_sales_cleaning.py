# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

pd.set_option("display.width", 120)
pd.set_option("display.max_columns", 20)

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010, 1011, 1012, 1013, 1014, 1015],
    "Date": pd.date_range("2026-01-01", periods=15, freq="3D"),
    "Region": ["North", "South", "East", "West", "North", np.nan, "East", "West", "South", "North",
               "East", "West", "South", "North", "East"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery", "Electronics",
                 "Clothing", np.nan, "Grocery", "Electronics", "Clothing", "Grocery", "Electronics", "Clothing"],
    "Product": ["Laptop", "Jeans", "Rice", "Phone", "Shirt", "Oil", "Tablet", "Jacket", "Sugar", "Flour",
                "Camera", "Shoes", "Tea", "Speaker", "Cap"],
    "Units_Sold": [5, 12, 40, 8, np.nan, 25, 6, 10, 30, 22, 4, np.nan, 35, 9, 15],
    "Unit_Price": [55000, 1800, 60, 25000, 1200, 150, 30000, 3500, 45, np.nan, 40000, 2500, 300, 4500, 250],
}
df = pd.DataFrame(data)
# add 2 intentional duplicate rows
df = pd.concat([df, df.iloc[[2]], df.iloc[[7]]], ignore_index=True)

print("RAW DATA SHAPE:", df.shape)
print("Missing values:\n", df.isna().sum(), sep="")
print("Duplicate rows:", df.duplicated().sum())

# ---- Cleaning ----
df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
print("\nAfter cleaning ->", df.shape, "| Missing:", int(df.isna().sum().sum()))

# ---- Series arithmetic / alignment ----
df = df.set_index("Order_ID")
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\nCleaned data:\n", df)

# ---- loc / iloc ----
print("\nloc  - Orders 1003..1006, selected columns:\n", df.loc[1003:1006, ["Product", "Total_Sales"]])
print("\niloc - First 3 rows, first 4 columns:\n", df.iloc[:3, :4])
print("\nHigh-value sales (> 100000):\n", df.loc[df["Total_Sales"] > 100000, ["Region", "Product", "Total_Sales"]])

# ---- Grouped summaries ----
for key in ("Region", "Category"):
    print(f"\nSummary by {key}:\n", df.groupby(key)["Total_Sales"].agg(["sum", "mean", "count"]).round(2))

print("\nUnits_Sold & Total_Sales describe():\n", df[["Units_Sold", "Total_Sales"]].describe().round(2))
df.to_csv("clean_sales.csv")
