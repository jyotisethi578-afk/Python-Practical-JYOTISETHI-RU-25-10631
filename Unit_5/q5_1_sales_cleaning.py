# Name: JYOTI SETHI | Roll No: RU-25-10631 | Unit: 5 | Question: 5.1
# End-to-End Sales Data Cleaning & Aggregation
import numpy as np
import pandas as pd

data = {
    "Order_ID": [1001, 1002, 1003, 1004, 1005, 1006, 1007, 1008, 1009, 1010,
                 1011, 1012, 1013, 1014, 1015, 1003, 1010],           # last 2 are duplicates
    "Date": pd.date_range("2026-11-01", periods=15).tolist() + [pd.Timestamp("2026-11-03"), pd.Timestamp("2026-11-10")],
    "Region": ["North", "South", "East", "West", "North", "South", "East", "West", "North",
               "South", np.nan, "West", "North", "South", "East", "East", "South"],
    "Category": ["Electronics", "Clothing", "Grocery", "Electronics", "Clothing", "Grocery",
                 "Electronics", "Clothing", "Grocery", "Electronics", "Clothing", np.nan,
                 "Electronics", "Clothing", "Grocery", "Grocery", "Electronics"],
    "Product": ["Phone", "Shirt", "Rice", "Laptop", "Jeans", "Oil", "Tablet", "Jacket", "Sugar",
                "Camera", "Shoes", "Flour", "Speaker", "Saree", "Tea", "Rice", "Camera"],
    "Units_Sold": [5, 10, 50, 2, 8, 30, 4, 6, 40, np.nan, 12, 25, 7, 9, 35, 50, np.nan],
    "Unit_Price": [15000, 800, 60, 55000, 1500, 150, 20000, 3000, 45, 30000, 2000, 40, 4000,
                   2500, np.nan, 60, 30000],
}
df = pd.DataFrame(data)
print("Raw data shape:", df.shape)
print("Missing values:\n", df.isna().sum(), "\n")

df = df.drop_duplicates()
print("After removing duplicates:", df.shape)

# Impute: numeric -> median, categorical -> mode
for col in ["Units_Sold", "Unit_Price"]:
    df[col] = df[col].fillna(df[col].median())
for col in ["Region", "Category"]:
    df[col] = df[col].fillna(df[col].mode()[0])

# Series arithmetic (index aligned)
df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
print("\nCleaned data:\n", df.to_string(index=False))

print("\nloc  -> Electronics orders:\n", df.loc[df["Category"] == "Electronics", ["Order_ID", "Product", "Total_Sales"]])
print("\niloc -> first 3 rows, first 4 columns:\n", df.iloc[:3, :4])

print("\nGrouped by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\nGrouped by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
print("\ndescribe():\n", df[["Units_Sold", "Unit_Price", "Total_Sales"]].describe())

df.to_csv("cleaned_sales.csv", index=False)
print("\nSaved cleaned_sales.csv")
