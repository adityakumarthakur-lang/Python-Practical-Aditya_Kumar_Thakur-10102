# Name: Aditya Kumar Thakur | Roll No: 10102 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

rows = [
    (1, "2026-01-05", "North", "Electronics", "Phone", 3, 15000),
    (2, "2026-01-07", "South", "Electronics", "Laptop", 2, 55000),
    (3, "2026-01-09", "East", "Clothing", "Shirt", 10, 800),
    (4, "2026-01-12", "West", "Clothing", "Jeans", np.nan, 1500),
    (5, "2026-01-15", "North", "Grocery", "Rice", 20, 60),
    (6, "2026-01-18", "South", "Grocery", "Oil", 15, np.nan),
    (7, "2026-01-20", "East", "Electronics", "Tablet", 4, 20000),
    (8, "2026-01-22", "West", "Electronics", "Phone", 5, 15000),
    (9, "2026-01-25", "North", "Clothing", "Jacket", 6, 2500),
    (10, "2026-01-27", "South", "Clothing", "Shirt", 12, 800),
    (11, "2026-01-29", None, "Grocery", "Sugar", 30, 45),
    (12, "2026-02-01", "East", "Grocery", "Rice", 25, 60),
    (13, "2026-02-03", "West", "Electronics", "Laptop", 1, 55000),
    (14, "2026-02-05", "North", "Clothing", "Jeans", 8, 1500),
    (15, "2026-02-07", "South", "Electronics", "Tablet", 3, 20000),
    (15, "2026-02-07", "South", "Electronics", "Tablet", 3, 20000),   # duplicate
    (3, "2026-01-09", "East", "Clothing", "Shirt", 10, 800),          # duplicate
]
df = pd.DataFrame(rows, columns=["Order_ID", "Date", "Region", "Category",
                                 "Product", "Units_Sold", "Unit_Price"])
df["Date"] = pd.to_datetime(df["Date"])
print("Missing values:\n", df.isna().sum(), "\n")

df = df.drop_duplicates().reset_index(drop=True)
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
print("Rows after cleaning:", len(df))

df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]     # Series arithmetic

print("\nTop 3 rows (iloc):\n", df.iloc[:3])
print("\nElectronics in North/South (loc):\n",
      df.loc[(df["Category"] == "Electronics") & df["Region"].isin(["North", "South"]),
             ["Order_ID", "Region", "Product", "Total_Sales"]])

print("\nBy Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nBy Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe())
df.to_csv("clean_sales.csv", index=False)
