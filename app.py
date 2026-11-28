
import os
import pandas as pd
import streamlit as st
import plotly.express as px

from sqlalchemy import create_engine, URL
from dotenv import load_dotenv


# =====================================================
# 1. PAGE CONFIGURATION
# =====================================================

st.set_page_config(
    page_title="Business Sales & Revenue Intelligence",
    page_icon="📊",
    layout="wide"
)

# Professional dashboard styling
st.markdown("""
<style>
    .block-container {
        padding-top: 1.5rem;
        padding-bottom: 2rem;
    }

    [data-testid="stMetric"] {
        background-color: #F0F4F8;
        border: 1px solid #D9E2EC;
        padding: 15px;
        border-radius: 10px;
    }

    [data-testid="stMetricLabel"] {
        color: #334E68;
    }

    h1, h2, h3 {
        color: #163A5F;
    }
</style>
""", unsafe_allow_html=True)


# =====================================================
# 2. DATABASE CONNECTION
# =====================================================

load_dotenv()


@st.cache_resource
def get_engine():

    connection_url = URL.create(
        drivername="mysql+pymysql",
        username=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        host=os.getenv("DB_HOST"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME")
    )

    return create_engine(connection_url)


# =====================================================
# 3. LOAD DATA
# =====================================================

@st.cache_data(ttl=600)
def load_data():

    engine = get_engine()

    df = pd.read_sql("SELECT * FROM sales", engine)

    df["order_date"] = pd.to_datetime(df["order_date"])
    df["ship_date"] = pd.to_datetime(df["ship_date"])

    return df


try:
    df = load_data()

except Exception as error:
    st.error("Unable to load sales data from MySQL.")
    st.exception(error)
    st.stop()


# =====================================================
# 4. DASHBOARD HEADER
# =====================================================

st.title("Business Sales & Revenue Intelligence")

st.caption(
    "Interactive business intelligence platform | "
    "Sales performance | Profitability | Customer analytics"
)

st.divider()


# =====================================================
# 5. SIDEBAR FILTERS
# =====================================================

st.sidebar.title("Dashboard Controls")

st.sidebar.caption(
    "Choose your filters below. All dashboard sections "
    "will update using your selections."
)

# Date filter
min_date = df["order_date"].min().date()
max_date = df["order_date"].max().date()

selected_dates = st.sidebar.date_input(
    "Order Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

# Region filter
region_options = sorted(df["region"].dropna().unique())

selected_regions = st.sidebar.multiselect(
    "Select Region",
    region_options,
    default=region_options
)

# Category filter
category_options = sorted(df["category"].dropna().unique())

selected_categories = st.sidebar.multiselect(
    "Select Category",
    category_options,
    default=category_options
)

# Segment filter
segment_options = sorted(df["segment"].dropna().unique())

selected_segments = st.sidebar.multiselect(
    "Select Customer Segment",
    segment_options,
    default=segment_options
)

# Shipping mode filter
ship_options = sorted(df["ship_mode"].dropna().unique())

selected_ship_modes = st.sidebar.multiselect(
    "Select Shipping Mode",
    ship_options,
    default=ship_options
)

st.sidebar.divider()

st.sidebar.caption(
    "Tip: Remove selected options to narrow down "
    "your business analysis."
)


# =====================================================
# 6. APPLY ALL FILTERS
# =====================================================

filtered_df = df.copy()

if isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 2:

    start_date, end_date = selected_dates

    filtered_df = filtered_df[
        (filtered_df["order_date"].dt.date >= start_date)
        &
        (filtered_df["order_date"].dt.date <= end_date)
    ]

elif isinstance(selected_dates, (tuple, list)) and len(selected_dates) == 1:

    selected_date = selected_dates[0]

    filtered_df = filtered_df[
        filtered_df["order_date"].dt.date == selected_date
    ]


filtered_df = filtered_df[
    filtered_df["region"].isin(selected_regions)
]

filtered_df = filtered_df[
    filtered_df["category"].isin(selected_categories)
]

filtered_df = filtered_df[
    filtered_df["segment"].isin(selected_segments)
]

filtered_df = filtered_df[
    filtered_df["ship_mode"].isin(selected_ship_modes)
]


# =====================================================
# 7. HANDLE EMPTY FILTER RESULTS
# =====================================================

if filtered_df.empty:

    st.warning(
        "No sales records match your selected filters. "
        "Please change your filter selections."
    )

    st.stop()


# =====================================================
# 8. CALCULATE KPI METRICS
# =====================================================

total_revenue = filtered_df["sales"].sum()

total_profit = filtered_df["profit"].sum()

total_orders = filtered_df["order_id"].nunique()

total_customers = filtered_df["customer_id"].nunique()

total_quantity = filtered_df["quantity"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue != 0 else 0
)


# =====================================================
# 9. KPI CARDS
# =====================================================

st.subheader("Business Performance Overview")

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric(
    "Total Revenue",
    f"${total_revenue:,.2f}"
)

c2.metric(
    "Total Profit",
    f"${total_profit:,.2f}"
)

c3.metric(
    "Total Orders",
    f"{total_orders:,}"
)

c4.metric(
    "Total Customers",
    f"{total_customers:,}"
)

c5.metric(
    "Profit Margin",
    f"{profit_margin:.2f}%"
)

st.caption(
    f"Showing {len(filtered_df):,} sales records | "
    f"Total quantity sold: {total_quantity:,}"
)

st.divider()


# =====================================================
# 10. DASHBOARD TABS
# =====================================================

overview_tab, product_tab, customer_tab, region_tab, data_tab = st.tabs([
    "Overview",
    "Product Analysis",
    "Customer Analysis",
    "Regional Analysis",
    "Data Explorer"
])


# =====================================================
# TAB 1: BUSINESS OVERVIEW
# =====================================================

with overview_tab:

    st.subheader("Sales and Profitability Overview")

    col1, col2 = st.columns(2)

    # Monthly trend
    monthly_metric = col1.selectbox(
        "Choose Monthly Trend Metric",
        ["Revenue", "Profit"],
        key="monthly_metric"
    )

    monthly_data = (
        filtered_df
        .set_index("order_date")
        .resample("MS")
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum")
        )
        .reset_index()
    )

    monthly_chart = px.line(
        monthly_data,
        x="order_date",
        y=monthly_metric,
        markers=True,
        title=f"Monthly {monthly_metric} Trend",
        labels={
            "order_date": "Month",
            monthly_metric: f"{monthly_metric} ($)"
        }
    )

    monthly_chart.update_layout(
        hovermode="x unified"
    )

    col1.plotly_chart(
        monthly_chart,
        use_container_width=True
    )

    # Category comparison
    category_metric = col2.selectbox(
        "Choose Category Metric",
        ["Revenue", "Profit"],
        key="category_metric"
    )

    category_data = (
        filtered_df
        .groupby("category", as_index=False)
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum")
        )
        .sort_values(category_metric, ascending=False)
    )

    category_chart = px.bar(
        category_data,
        x="category",
        y=category_metric,
        color="category",
        title=f"{category_metric} by Product Category",
        labels={
            "category": "Category",
            category_metric: f"{category_metric} ($)"
        }
    )

    col2.plotly_chart(
        category_chart,
        use_container_width=True
    )

    st.divider()

    col3, col4 = st.columns(2)

    # Regional revenue
    region_data = (
        filtered_df
        .groupby("region", as_index=False)
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum")
        )
        .sort_values("Revenue", ascending=True)
    )

    region_chart = px.bar(
        region_data,
        x="Revenue",
        y="region",
        orientation="h",
        color="Revenue",
        title="Regional Revenue Comparison",
        labels={
            "region": "Region",
            "Revenue": "Revenue ($)"
        }
    )

    col3.plotly_chart(
        region_chart,
        use_container_width=True
    )

    # Revenue distribution
    category_pie = px.pie(
        category_data,
        names="category",
        values="Revenue",
        hole=0.5,
        title="Revenue Contribution by Category"
    )

    col4.plotly_chart(
        category_pie,
        use_container_width=True
    )

    st.divider()

    # Sales and profit relationship
    st.subheader("Sales vs Profit Relationship")

    scatter_data = filtered_df

    if len(scatter_data) > 3000:
        scatter_data = scatter_data.sample(
            3000,
            random_state=42
        )

    scatter_chart = px.scatter(
        scatter_data,
        x="sales",
        y="profit",
        color="category",
        hover_data=["product_name", "region"],
        opacity=0.65,
        title="Relationship Between Sales and Profit"
    )

    scatter_chart.add_hline(
        y=0,
        line_dash="dash"
    )

    st.plotly_chart(
        scatter_chart,
        use_container_width=True
    )


# =====================================================
# TAB 2: PRODUCT ANALYSIS
# =====================================================

with product_tab:

    st.subheader("Product Performance Analysis")

    top_n = st.slider(
        "Number of Products to Display",
        min_value=5,
        max_value=20,
        value=10,
        key="product_top_n"
    )

    product_data = (
        filtered_df
        .groupby(
            ["product_id", "product_name", "category", "sub_category"],
            as_index=False
        )
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum"),
            Quantity=("quantity", "sum")
        )
    )

    product_data["Profit Margin"] = (
        product_data["Profit"]
        / product_data["Revenue"].replace(0, pd.NA)
        * 100
    )

    col1, col2 = st.columns(2)

    # Top products
    top_products = product_data.nlargest(top_n, "Revenue")

    top_chart = px.bar(
        top_products.sort_values("Revenue"),
        x="Revenue",
        y="product_name",
        orientation="h",
        color="Revenue",
        title=f"Top {top_n} Products by Revenue"
    )

    col1.plotly_chart(
        top_chart,
        use_container_width=True
    )

    # Most profitable products
    profitable_products = product_data.nlargest(
        top_n, "Profit"
    )

    profit_chart = px.bar(
        profitable_products.sort_values("Profit"),
        x="Profit",
        y="product_name",
        orientation="h",
        color="Profit",
        title=f"Top {top_n} Products by Profit"
    )

    col2.plotly_chart(
        profit_chart,
        use_container_width=True
    )

    st.divider()

    # Loss-making products
    loss_products = product_data.nsmallest(
        top_n, "Profit"
    )

    loss_chart = px.bar(
        loss_products.sort_values("Profit"),
        x="Profit",
        y="product_name",
        orientation="h",
        color="Profit",
        title=f"Lowest {top_n} Products by Profit"
    )

    st.plotly_chart(
        loss_chart,
        use_container_width=True
    )

    # Subcategory analysis
    subcategory_data = (
        filtered_df
        .groupby("sub_category", as_index=False)
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum")
        )
    )

    subcategory_chart = px.bar(
        subcategory_data,
        x="sub_category",
        y=["Revenue", "Profit"],
        barmode="group",
        title="Subcategory Revenue and Profit Comparison"
    )

    st.plotly_chart(
        subcategory_chart,
        use_container_width=True
    )


# =====================================================
# TAB 3: CUSTOMER ANALYSIS
# =====================================================

with customer_tab:

    st.subheader("Customer Performance Analysis")

    customer_top_n = st.slider(
        "Number of Customers to Display",
        5,
        20,
        10,
        key="customer_top_n"
    )

    customer_data = (
        filtered_df
        .groupby(
            ["customer_id", "customer_name", "segment"],
            as_index=False
        )
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum"),
            Orders=("order_id", "nunique")
        )
    )

    col1, col2 = st.columns(2)

    # Top customers
    top_customers = customer_data.nlargest(
        customer_top_n, "Revenue"
    )

    customer_chart = px.bar(
        top_customers.sort_values("Revenue"),
        x="Revenue",
        y="customer_name",
        orientation="h",
        color="Revenue",
        title=f"Top {customer_top_n} Customers by Revenue"
    )

    col1.plotly_chart(
        customer_chart,
        use_container_width=True
    )

    # Segment revenue
    segment_data = (
        filtered_df
        .groupby("segment", as_index=False)
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum")
        )
    )

    segment_chart = px.pie(
        segment_data,
        names="segment",
        values="Revenue",
        hole=0.45,
        title="Revenue Contribution by Customer Segment"
    )

    col2.plotly_chart(
        segment_chart,
        use_container_width=True
    )

    st.divider()

    # Customer revenue table
    st.subheader("Customer Performance Details")

    st.dataframe(
        customer_data.sort_values(
            "Revenue", ascending=False
        ),
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# TAB 4: REGIONAL ANALYSIS
# =====================================================

with region_tab:

    st.subheader("Geographical Sales Performance")

    region_data = (
        filtered_df
        .groupby("region", as_index=False)
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum"),
            Orders=("order_id", "nunique")
        )
    )

    region_data["Profit Margin"] = (
        region_data["Profit"]
        / region_data["Revenue"].replace(0, pd.NA)
        * 100
    )

    col1, col2 = st.columns(2)

    regional_revenue_chart = px.bar(
        region_data,
        x="region",
        y="Revenue",
        color="region",
        title="Revenue by Region"
    )

    col1.plotly_chart(
        regional_revenue_chart,
        use_container_width=True
    )

    regional_profit_chart = px.bar(
        region_data,
        x="region",
        y="Profit",
        color="region",
        title="Profit by Region"
    )

    col2.plotly_chart(
        regional_profit_chart,
        use_container_width=True
    )

    st.divider()

    # State-level analysis
    state_data = (
        filtered_df
        .groupby("state", as_index=False)
        .agg(
            Revenue=("sales", "sum"),
            Profit=("profit", "sum")
        )
        .sort_values("Revenue", ascending=False)
    )

    state_top_n = st.slider(
        "Number of States to Display",
        5,
        20,
        10,
        key="state_top_n"
    )

    state_chart = px.bar(
        state_data.head(state_top_n).sort_values("Revenue"),
        x="Revenue",
        y="state",
        orientation="h",
        color="Revenue",
        title=f"Top {state_top_n} States by Revenue"
    )

    st.plotly_chart(
        state_chart,
        use_container_width=True
    )

    st.dataframe(
        region_data,
        use_container_width=True,
        hide_index=True
    )


# =====================================================
# TAB 5: DATA EXPLORER
# =====================================================

with data_tab:

    st.subheader("Filtered Sales Data Explorer")

    st.caption(
        "Explore the records matching your selected dashboard filters."
    )

    st.write(
        f"Total filtered records: {len(filtered_df):,}"
    )

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    csv_data = filtered_df.to_csv(
        index=False
    ).encode("utf-8")

    st.download_button(
        label="Download Filtered Data as CSV",
        data=csv_data,
        file_name="filtered_sales_data.csv",
        mime="text/csv"
    )


# =====================================================
# 11. FOOTER
# =====================================================

st.divider()

st.caption(
    "Business Sales & Revenue Intelligence | "
    "Developed using Python, MySQL, Pandas, Plotly and Streamlit"
)
