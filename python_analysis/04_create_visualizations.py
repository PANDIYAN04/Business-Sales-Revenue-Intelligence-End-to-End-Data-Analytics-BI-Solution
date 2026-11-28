
import os
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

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

# Create output folder
output_folder = os.path.join(
    os.path.dirname(__file__),
    "visualizations"
)
os.makedirs(output_folder, exist_ok=True)

sns.set_theme(style="whitegrid")

try:
    # Load sales data
    df = pd.read_sql("SELECT * FROM sales", engine)

    # Convert date column
    df["order_date"] = pd.to_datetime(df["order_date"])

    print("Creating business visualizations...")

    # --------------------------------
    # 1. Revenue and Profit KPIs
    # --------------------------------
    total_revenue = df["sales"].sum()
    total_profit = df["profit"].sum()

    fig, ax = plt.subplots(figsize=(8, 5))

    metrics = ["Total Revenue", "Total Profit"]
    values = [total_revenue, total_profit]

    sns.barplot(x=metrics, y=values, ax=ax)

    ax.set_title("Overall Business Performance")
    ax.set_ylabel("Amount ($)")
    ax.set_xlabel("")

    for i, value in enumerate(values):
        ax.text(i, value, f"${value:,.0f}", ha="center", va="bottom")

    plt.tight_layout()
    plt.savefig(os.path.join(output_folder, "01_business_kpis.png"), dpi=300)
    plt.close()

    # --------------------------------
    # 2. Category Performance
    # --------------------------------
    category_data = df.groupby("category", as_index=False).agg(
        Revenue=("sales", "sum"),
        Profit=("profit", "sum")
    )

    category_long = category_data.melt(
        id_vars="category",
        value_vars=["Revenue", "Profit"],
        var_name="Metric",
        value_name="Amount"
    )

    plt.figure(figsize=(9, 6))

    sns.barplot(
        data=category_long,
        x="category",
        y="Amount",
        hue="Metric"
    )

    plt.title("Revenue and Profit by Category")
    plt.xlabel("Product Category")
    plt.ylabel("Amount ($)")
    plt.tight_layout()

    plt.savefig(os.path.join(output_folder, "02_category_performance.png"), dpi=300)
    plt.close()

    # --------------------------------
    # 3. Monthly Revenue Trend
    # --------------------------------
    monthly_data = df.set_index("order_date").resample("MS")["sales"].sum().reset_index()

    plt.figure(figsize=(12, 6))

    sns.lineplot(
        data=monthly_data,
        x="order_date",
        y="sales",
        marker="o"
    )

    plt.title("Monthly Revenue Trend")
    plt.xlabel("Month")
    plt.ylabel("Revenue ($)")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig(os.path.join(output_folder, "03_monthly_revenue_trend.png"), dpi=300)
    plt.close()

    # --------------------------------
    # 4. Regional Performance
    # --------------------------------
    region_data = df.groupby("region", as_index=False)["sales"].sum()
    region_data = region_data.sort_values("sales", ascending=False)

    plt.figure(figsize=(9, 6))

    sns.barplot(
        data=region_data,
        x="sales",
        y="region"
    )

    plt.title("Revenue by Region")
    plt.xlabel("Revenue ($)")
    plt.ylabel("Region")
    plt.tight_layout()

    plt.savefig(os.path.join(output_folder, "04_regional_performance.png"), dpi=300)
    plt.close()

    # --------------------------------
    # 5. Top 10 Customers
    # --------------------------------
    customer_data = df.groupby("customer_name")["sales"].sum()
    customer_data = customer_data.nlargest(10).reset_index()

    plt.figure(figsize=(10, 7))

    sns.barplot(
        data=customer_data,
        x="sales",
        y="customer_name"
    )

    plt.title("Top 10 Customers by Revenue")
    plt.xlabel("Revenue ($)")
    plt.ylabel("Customer")
    plt.tight_layout()

    plt.savefig(os.path.join(output_folder, "05_top_customers.png"), dpi=300)
    plt.close()

    # --------------------------------
    # 6. Sales vs Profit
    # --------------------------------
    plt.figure(figsize=(9, 6))

    sns.scatterplot(
        data=df,
        x="sales",
        y="profit",
        hue="category",
        alpha=0.6
    )

    plt.axhline(0, linestyle="--")
    plt.title("Sales vs Profit Analysis")
    plt.xlabel("Sales ($)")
    plt.ylabel("Profit ($)")
    plt.tight_layout()

    plt.savefig(os.path.join(output_folder, "06_sales_vs_profit.png"), dpi=300)
    plt.close()

    print("\nAll visualizations created successfully!")

    print("\nSaved charts:")
    for filename in sorted(os.listdir(output_folder)):
        print(filename)

except Exception as error:
    print("Visualization error:", error)

finally:
    engine.dispose()
