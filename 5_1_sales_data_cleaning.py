# Unit 5 - Question 5.1: Sales Data Cleaning using Pandas
import pandas as pd
import numpy as np

data = {
    "Order_ID": range(1001, 1016),
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
               "North", "South", "East", "West", "North", "South", "East"],
    "Category": ["Food", "Tech", "Food", "Clothing", "Tech", "Food", "Clothing", "Tech",
                 "Food", "Clothing", "Tech", "Food", "Clothing", "Tech", "Food"],
    "Product": ["Rice", "Mouse", "Tea", "Shirt", "Keyboard", "Oil", "Jeans", "Monitor",
                "Wheat", "Shoes", "Speaker", "Sugar", "Jacket", "Camera", "Salt"],
    "Units_Sold": [10, 5, np.nan, 8, 3, 12, 4, 2, 15, 6, 5, 9, 3, 2, 7],
    "Unit_Price": [50, 500, 100, 800, 700, 120, 1000, 6000, 40, np.nan, 1500, 45, 2000, 3000, 30]
}
df = pd.DataFrame(data)
df = pd.concat([df, df.iloc[[0, 1]]], ignore_index=True)  # Two duplicate rows

print("Original data:")
print(df)
df = df.drop_duplicates()
df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]

print("\nCleaned data:")
print(df)
print("\nUsing loc:")
print(df.loc[df["Total_Sales"] > 1000, ["Order_ID", "Product", "Total_Sales"]])
print("\nUsing iloc:")
print(df.iloc[:5])
print("\nRegion summary:")
print(df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nCategory summary:")
print(df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nDescription:")
print(df.describe())
df.to_csv("cleaned_sales.csv", index=False)
print("Saved cleaned_sales.csv")
