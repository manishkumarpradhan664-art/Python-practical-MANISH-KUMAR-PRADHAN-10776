# Name: MANISH KUMAR PRADHAN | Roll No: RU-25-10776 | Unit: 5 | Question: 5.1
"""End-to-End Sales Data Cleaning & Aggregation."""

import pandas as pd

data = [
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Furniture", "Chair", 2, 2500],
    [1003, "2026-01-04", "East", "Electronics", "Keyboard", 4, 900],
    [1004, "2026-01-05", "West", "Stationery", "Notebook", 10, 60],
    [1005, "2026-01-06", "North", "Furniture", "Desk", 1, 7000],
    [1006, "2026-01-07", "South", "Electronics", "Monitor", 2, 8500],
    [1007, "2026-01-08", "East", "Stationery", "Pen", 20, 15],
    [1008, "2026-01-09", "West", "Furniture", "Shelf", 2, 3200],
    [1009, "2026-01-10", "North", "Electronics", "Mouse", None, 500],
    [1010, "2026-01-11", "South", "Stationery", "Notebook", 8, None],
    [1011, "2026-01-12", "East", "Furniture", "Chair", 3, 2500],
    [1012, "2026-01-13", "West", "Electronics", "Keyboard", 5, 900],
    [1013, "2026-01-14", "North", "Stationery", "Pen", 15, 15],
    [1014, "2026-01-15", "South", "Furniture", "Desk", 1, 7000],
    [1015, "2026-01-16", "East", "Electronics", "Monitor", 1, 8500],
    [1001, "2026-01-02", "North", "Electronics", "Mouse", 3, 500],
    [1002, "2026-01-03", "South", "Furniture", "Chair", 2, 2500],
]
columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)
print("Original rows:", len(df))
df = df.drop_duplicates().copy()
print("After removing duplicates:", len(df))

df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
for column in ["Region", "Category", "Product"]:
    df[column] = df[column].fillna(df[column].mode()[0] if not df[column].mode().empty else "Unknown")

# Series arithmetic; matching indexes align automatically.
units = df["Units_Sold"]
price = df["Unit_Price"]
df["Total_Sales"] = units.mul(price)
print("\nCleaned data (loc):\n", df.loc[df["Total_Sales"] >= 2000, ["Order_ID", "Product", "Total_Sales"]])
print("\nFirst five rows (iloc):\n", df.iloc[:5])

print("\nGrouped by Region:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
