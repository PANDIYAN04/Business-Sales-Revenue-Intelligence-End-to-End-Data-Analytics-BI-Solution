
import os
import pandas as pd

from sqlalchemy import create_engine, URL
from dotenv import load_dotenv

# Load database credentials
load_dotenv()

# Connect to MySQL
connection_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", "3306")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(connection_url)

try:
    # Load sales data
    df = pd.read_sql("SELECT * FROM sales", engine)

    print("\n========== BUSINESS SALES ANALYSIS ==========")

    # 1. Overall Business Performance
    total_revenue = df["sales"].sum()
    total_profit = df["profit"].sum()
    total_orders = df["order_id"].nunique()
    total_customers = df["customer_id"].nunique()
    total_quantity = df["quantity"].sum()

    profit_margin = (total_profit / total_revenue) * 100

    print("\n1. OVERALL BUSINESS PERFORMANCE")
    print("--------------------------------")
    print(f"Total Revenue: ${total_revenue:,.2f}")
    print(f"Total Profit: ${total_profit:,.2f}")
    print(f"Total Orders: {total_orders:,}")
    print(f"Total Customers: {total_customers:,}")
    print(f"Total Quantity Sold: {total_quantity:,}")
    print(f"Profit Margin: {profit_margin:.2f}%")

    # 2. Category Performance
    category_analysis = df.groupby("category").agg(
        total_revenue=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum")
    ).reset_index()

    category_analysis["profit_margin"] = (
        category_analysis["total_profit"]
        / category_analysis["total_revenue"] * 100
    )

    print("\n2. CATEGORY PERFORMANCE")
    print("-----------------------")
    print(category_analysis.round(2).to_string(index=False))

    # 3. Regional Performance
    regional_analysis = df.groupby("region").agg(
        total_revenue=("sales", "sum"),
        total_profit=("profit", "sum")
    ).reset_index()

    regional_analysis["profit_margin"] = (
        regional_analysis["total_profit"]
        / regional_analysis["total_revenue"] * 100
    )

    print("\n3. REGIONAL PERFORMANCE")
    print("-----------------------")
    print(
        regional_analysis
        .sort_values("total_revenue", ascending=False)
        .round(2)
        .to_string(index=False)
    )

    # 4. Top 10 Customers
    customer_analysis = df.groupby(
        ["customer_id", "customer_name"]
    ).agg(
        total_revenue=("sales", "sum"),
        total_profit=("profit", "sum")
    ).reset_index()

    top_customers = customer_analysis.sort_values(
        "total_revenue", ascending=False
    ).head(10)

    print("\n4. TOP 10 CUSTOMERS")
    print("------------------")
    print(top_customers.round(2).to_string(index=False))

    # 5. Top 10 Products
    product_analysis = df.groupby(
        ["product_id", "product_name"]
    ).agg(
        total_revenue=("sales", "sum"),
        total_profit=("profit", "sum"),
        total_quantity=("quantity", "sum")
    ).reset_index()

    top_products = product_analysis.sort_values(
        "total_revenue", ascending=False
    ).head(10)

    print("\n5. TOP 10 PRODUCTS")
    print("-----------------")
    print(top_products.round(2).to_string(index=False))

    # 6. Best and Worst Performing Products by Profit
    print("\n6. TOP 5 MOST PROFITABLE PRODUCTS")
    print("--------------------------------")
    print(
        product_analysis.sort_values(
            "total_profit", ascending=False
        ).head(5).round(2).to_string(index=False)
    )

    print("\n7. TOP 5 LOSS-MAKING PRODUCTS")
    print("----------------------------")
    print(
        product_analysis.sort_values(
            "total_profit", ascending=True
        ).head(5).round(2).to_string(index=False)
    )

    print("\n========== ANALYSIS COMPLETED ==========")

except Exception as error:
    print("Analysis failed:", error)

finally:
    engine.dispose()
