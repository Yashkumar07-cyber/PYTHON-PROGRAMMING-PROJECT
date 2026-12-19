# Name: Yash Kumar Kohle
# Roll Number: RU-25-11627
# Unit: 5
# Question: 5.1

"""End-to-End Sales Data Cleaning & Aggregation (Pandas)"""
import numpy as np
import pandas as pd

pd.set_option("display.width", 140)
pd.set_option("display.max_columns", 20)


def build_data():
    df = pd.DataFrame({
        "Order_ID": range(1001, 1016),
        "Date": pd.date_range("2026-01-05", periods=15, freq="7D"),
        "Region": ["North", "South", "East", "West", "North", "South", "East", "West",
                   "North", "South", "East", "West", "North", "South", "East"],
        "Category": ["Electronics", "Furniture", "Clothing", "Electronics", "Clothing",
                     "Furniture", "Electronics", "Clothing", "Furniture", "Electronics",
                     "Clothing", "Furniture", "Electronics", "Clothing", "Furniture"],
        "Product": ["Phone", "Chair", "Shirt", "Laptop", "Jeans", "Desk", "Tablet", "Jacket",
                    "Sofa", "Camera", "Saree", "Shelf", "Phone", "Shirt", "Table"],
        "Units_Sold": [10, 5, 25, 4, 18, 3, 8, 12, 2, 6, 20, 9, 11, 30, 4],
        "Unit_Price": [15000, 3500, 800, 55000, 1500, 9000, 22000, 3200, 25000, 18000,
                       2500, 1800, 15000, 800, 12000],
    })
    # intentional missing values
    df.loc[2, "Units_Sold"] = np.nan
    df.loc[5, "Unit_Price"] = np.nan
    df.loc[7, "Region"] = np.nan
    df.loc[10, "Category"] = np.nan
    df.loc[12, "Units_Sold"] = np.nan
    # 2 duplicate rows
    return pd.concat([df, df.iloc[[1, 4]]], ignore_index=True)


def main():
    df = build_data()
    print("RAW DATA (with NaN and duplicates):\n", df, "\n")
    print("Missing values per column:\n", df.isna().sum(), "\n")
    print("Duplicate rows:", df.duplicated().sum())

    df = df.drop_duplicates().reset_index(drop=True)
    print("Rows after removing duplicates:", len(df))

    df["Units_Sold"] = df["Units_Sold"].fillna(df["Units_Sold"].median())
    df["Unit_Price"] = df["Unit_Price"].fillna(df["Unit_Price"].median())
    df["Region"] = df["Region"].fillna(df["Region"].mode()[0])
    df["Category"] = df["Category"].fillna(df["Category"].mode()[0])
    print("Missing values after cleaning:", int(df.isna().sum().sum()))

    # Series arithmetic (index-aligned)
    df["Total_Sales"] = df["Units_Sold"] * df["Unit_Price"]
    print("\nCLEANED DATA:\n", df)

    print("\nloc  - Region == 'North':\n", df.loc[df["Region"] == "North", ["Order_ID", "Product", "Total_Sales"]])
    print("\nloc  - Total_Sales > 100000:\n", df.loc[df["Total_Sales"] > 100000, ["Order_ID", "Product", "Total_Sales"]])
    print("\niloc - first 3 rows, columns 0-4:\n", df.iloc[:3, :5])

    print("\nGrouped by Region:\n", df.groupby("Region")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nGrouped by Category:\n", df.groupby("Category")["Total_Sales"].agg(["sum", "mean", "count"]))
    print("\nGrouped by Region & Category:\n",
          df.groupby(["Region", "Category"]).agg(Total=("Total_Sales", "sum"),
                                                  Avg=("Total_Sales", "mean"),
                                                  Orders=("Order_ID", "count")))
    print("\ndescribe():\n", df.describe())
    df.to_csv("cleaned_sales.csv", index=False)
    print("\nSaved cleaned_sales.csv")


if __name__ == "__main__":
    main()
