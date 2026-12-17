# Name: Niranjan Yadav
# Roll No: RU-25-10895
# Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation

import pandas as pd

data = [
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Books", "Python Book", 3, 400],
    [1003, "2026-01-03", "East", "Electronics", "Keyboard", 1, 1200],
    [1004, "2026-01-04", "West", "Clothing", "T-Shirt", 4, 350],
    [1005, "2026-01-05", "North", "Books", "Java Book", None, 550],
    [1006, "2026-01-06", "South", "Clothing", "Jeans", 2, None],
    [1007, "2026-01-07", "East", "Books", "Python Book", 1, 400],
    [1008, "2026-01-08", "West", "Electronics", "Mouse", 5, 500],
    [1009, "2026-01-09", "North", "Clothing", "Shirt", 2, 700],
    [1010, "2026-01-10", "South", "Electronics", "Monitor", 1, 8000],
    [1011, "2026-01-11", "East", "Clothing", "T-Shirt", 3, 350],
    [1012, "2026-01-12", "West", "Books", "Java Book", 2, 550],
    [1013, "2026-01-13", "North", "Electronics", "Keyboard", 2, 1200],
    [1014, "2026-01-14", "South", "Books", "Python Book", 2, 400],
    [1015, "2026-01-15", "East", "Clothing", "Jeans", 1, 900],
    [1001, "2026-01-01", "North", "Electronics", "Mouse", 2, 500],
    [1002, "2026-01-02", "South", "Books", "Python Book", 3, 400]
]

columns = ["Order_ID", "Date", "Region", "Category", "Product", "Units_Sold", "Unit_Price"]
df = pd.DataFrame(data, columns=columns)

print("Original data:\n", df)
print("\nMissing values:\n", df.isnull().sum())

df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned data:\n", df)
print("\nUsing loc:\n", df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc (first five rows):\n", df.iloc[:5])

print("\nRegion summary:\n",
      df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:\n",
      df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescribe:\n", df.describe(include="all"))

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
