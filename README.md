# Business Sales & Revenue Intelligence – End-to-End Data Analytics & BI Solution

## 1. Project Overview

The **Business Sales & Revenue Intelligence** project is an end-to-end data analytics and business intelligence solution developed to analyze retail sales data and generate meaningful business insights.

The project uses MySQL, SQL, Python, Streamlit, and Power BI to examine sales performance, profitability, customer behavior, product performance, and regional trends.

The primary objective is to transform raw retail transaction data into actionable insights that support better business decisions.

## 2. Business Problem

Retail businesses generate large amounts of sales transaction data. However, raw data alone does not provide sufficient information for understanding business performance.

Businesses need answers to questions such as:

- What is the total revenue and profit?
- Which product categories generate the highest revenue?
- Which products contribute most to business profitability?
- Which regions perform best?
- Who are the most valuable customers?
- How does revenue change over time?
- Which areas of the business require improvement?

This project addresses these questions through SQL analysis, Python-based data analysis, and interactive business intelligence dashboards.

## 3. Project Objectives

- Analyze retail sales and profitability.
- Perform data cleaning and preprocessing.
- Store and manage sales data using MySQL.
- Perform basic and advanced SQL analysis.
- Identify high-performing product categories and subcategories.
- Analyze customer purchasing behavior.
- Evaluate regional sales performance.
- Identify important business KPIs.
- Develop an interactive Streamlit dashboard.
- Build an executive-level Power BI dashboard.
- Generate actionable business recommendations.

## 4. Dataset Information

**Dataset:** Sample Superstore Dataset

**Dataset size:**
- Records: 9,994
- Columns: 21

The dataset contains retail transaction information, including order details, customer information, product categories, geographical information, sales, quantity, discounts, and profit.

### Dataset Columns

| Column | Description |
|---|---|
| Row ID | Unique row identifier |
| Order ID | Unique order identifier |
| Order Date | Date when the order was placed |
| Ship Date | Date when the order was shipped |
| Ship Mode | Shipping method |
| Customer ID | Unique customer identifier |
| Customer Name | Customer name |
| Segment | Customer segment |
| Country | Country |
| City | City |
| State | State |
| Postal Code | Postal code |
| Region | Sales region |
| Product ID | Unique product identifier |
| Category | Product category |
| Sub-Category | Product subcategory |
| Product Name | Product name |
| Sales | Sales revenue |
| Quantity | Number of units sold |
| Discount | Discount applied |
| Profit | Profit generated |

## 5. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data analysis and preprocessing |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| MySQL 8.0 | Database management |
| SQL | Business data analysis |
| SQLAlchemy | Python–MySQL connectivity |
| PyMySQL | MySQL database connection |
| Streamlit | Interactive analytics dashboard |
| Plotly | Interactive charts and visualizations |
| Power BI Desktop | Business intelligence reporting |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

## 6. Project Workflow

The project follows an end-to-end analytics workflow:

1. Dataset collection and understanding.
2. Data inspection and quality checking.
3. Data cleaning and preprocessing.
4. Database creation using MySQL.
5. Loading sales data into MySQL.
6. SQL-based business analysis.
7. Python-based exploratory data analysis.
8. KPI calculation and visualization.
9. Development of an interactive Streamlit dashboard.
10. Development of an executive Power BI dashboard.
11. Business insights and recommendations.

## 7. Database Design

**Database Name:** `sales_intelligence`

**Table Name:** `sales`

MySQL 8.0 is used to store and manage the retail sales dataset.

The database enables structured querying and analysis of sales transactions.

SQL analysis covers:

- Overall business performance.
- Category and subcategory performance.
- Customer analysis.
- Product performance.
- Regional analysis.
- Time-series analysis.
- Profitability analysis.

## 8. SQL Analysis

The project includes multiple SQL analysis scripts covering different business areas.

| SQL Script | Analysis |
|---|---|
| 01_basic_business_analysis.sql | Overall sales and business KPIs |
| 02_advanced_business_analysis.sql | Advanced sales and profitability analysis |
| 03_customer_analysis.sql | Customer purchasing behavior |
| 04_product_analysis.sql | Product and category performance |
| 05_regional_analysis.sql | Regional sales and profit analysis |
| 06_time_series_analysis.sql | Monthly and yearly sales trends |

These queries help identify business performance patterns and support data-driven decision-making.

## 9. Python Data Analysis

Python is used for data extraction, preprocessing, exploratory analysis, KPI calculations, and visualization.

### Key Activities

- Connecting Python to MySQL.
- Loading sales data into Pandas DataFrames.
- Inspecting dataset structure.
- Checking missing values and duplicates.
- Analyzing sales and profit distributions.
- Calculating business KPIs.
- Analyzing category and regional performance.
- Generating analytical visualizations.

### Key Libraries

- Pandas
- NumPy
- Matplotlib
- Seaborn
- SQLAlchemy
- PyMySQL
- Python-dotenv

## 10. Key Business Metrics

The project focuses on the following business KPIs:

| KPI | Description |
|---|---|
| Total Revenue | Total sales generated |
| Total Profit | Total profit generated |
| Total Orders | Number of unique orders |
| Total Customers | Number of unique customers |
| Total Quantity | Total units sold |
| Profit Margin | Profit as a percentage of revenue |
| Average Order Value | Average revenue per order |

### KPI Formulas

**Total Revenue**

```sql
SUM(Sales)
```

**Total Profit**

```sql
SUM(Profit)
```

**Total Orders**

```sql
COUNT(DISTINCT Order_ID)
```

**Total Customers**

```sql
COUNT(DISTINCT Customer_ID)
```

**Profit Margin**

```text
(Total Profit / Total Revenue) × 100
```

**Average Order Value**

```text
Total Revenue / Total Orders
```

## 11. Streamlit Interactive Dashboard

An interactive dashboard is developed using Streamlit and Plotly to explore business performance.

### Dashboard Features

- Overall business performance overview.
- Revenue and profit KPIs.
- Sales trend analysis.
- Category-wise sales analysis.
- Product performance analysis.
- Customer analysis.
- Regional performance analysis.
- Interactive filters.
- Detailed sales data explorer.
- Interactive visualizations.

The dashboard allows users to explore the dataset and understand business performance through charts, metrics, and filters.

### Run the Streamlit Application

From the project root directory, execute:

```bash
python -m streamlit run app.py
```

The application will normally open at:

```text
http://localhost:8501
```

## 12. Power BI Executive Dashboard

Power BI Desktop is used to develop an executive-level business intelligence dashboard.

The dashboard is designed to provide a consolidated view of business performance.

### Planned Dashboard Components

**KPI Cards**
- Total Revenue
- Total Profit
- Total Orders
- Total Customers
- Profit Margin

**Business Visualizations**
- Monthly Revenue Trend
- Revenue by Category
- Profit by Region
- Top 10 Customers
- Revenue by Subcategory
- Product Performance Table

**Interactive Filters**
- Order Date
- Region
- Category
- Customer Segment

The dashboard is designed to help business stakeholders monitor performance, identify trends, and make informed decisions.

## 13. Key Findings

The following findings are based on the verified SQL analysis results.

### Overall Business Performance

| Metric | Result |
|---|---:|
| Total Revenue | $2,272,450.07 |
| Total Profit | $282,858.46 |
| Profit Margin | 12.45% |
| Total Records | 9,994 |

### Category-Wise Revenue

| Category | Revenue |
|---|---:|
| Technology | $835,900.14 |
| Furniture | $733,047.06 |
| Office Supplies | $703,502.87 |

### Business Observations

- Technology generates the highest revenue among the three product categories.
- Furniture is the second-highest revenue-generating category.
- Office Supplies contributes a significant share of total revenue.
- The overall profit margin is approximately 12.45%.

These findings provide an initial understanding of business performance. Further customer, product, regional, and time-based analysis can provide additional insights.

## 14. Business Recommendations

Based on the available analysis, the following recommendations can support business improvement:

1. **Focus on High-Performing Categories:** Continue monitoring Technology sales performance and identify opportunities to improve category growth.

2. **Improve Profitability:** Evaluate product-level discounts and profit margins to identify opportunities to increase profitability.

3. **Optimize Product Strategy:** Analyze product performance to identify products that generate strong revenue and profit.

4. **Improve Customer Retention:** Use customer-level analysis to identify valuable customers and develop suitable retention strategies.

5. **Monitor Regional Performance:** Compare sales and profitability across regions to identify underperforming markets.

6. **Track Business KPIs:** Regularly monitor revenue, profit, orders, and profit margin to evaluate overall business performance.

## 15. Project Structure

The following is the intended project directory structure. Adjust file and folder names to match the actual files in your repository.

```text
Business-Sales-Revenue-Intelligence/
│
├── data/
│   └── Sample-Superstore.csv
│
├── sql/
│   └── analysis/
│       ├── 01_basic_business_analysis.sql
│       ├── 02_advanced_business_analysis.sql
│       ├── 03_customer_analysis.sql
│       ├── 04_product_analysis.sql
│       ├── 05_regional_analysis.sql
│       └── 06_time_series_analysis.sql
│
├── python_analysis/
│   ├── 01_database_connection.py
│   ├── 02_load_sales_data.py
│   ├── 03_business_analysis.py
│   ├── 04_create_visualizations.py
│   └── visualizations/
│
├── power_bi/
│   └── Business_Sales_Revenue_Intelligence.pbix
│
├── reports/
│   └── Business_Sales_Revenue_Intelligence_Project_Report.pdf
│
├── app.py
├── requirements.txt
├── .env
├── .gitignore
└── README.md
```

## 16. Installation and Setup

Follow these instructions to run the project locally.

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Business-Sales-Revenue-Intelligence
```

### Step 3: Create a Virtual Environment

```bash
python -m venv .venv
```

### Step 4: Activate the Virtual Environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### Step 5: Install Required Libraries

```bash
python -m pip install -r requirements.txt
```

### Step 6: Configure MySQL

Ensure MySQL Server 8.0 is installed and running.

Create the database:

```sql
CREATE DATABASE sales_intelligence;
```

Create a `.env` file in the project root directory:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=sales_intelligence
```

Replace the placeholder password with your own local MySQL password.

**Important:** Never upload your `.env` file or database credentials to GitHub.

### Step 7: Load the Dataset

Use the Python database connection and data-loading scripts to connect to MySQL and load the Sample Superstore dataset into the `sales` table.

### Step 8: Execute SQL Analysis

Open MySQL Workbench, connect to your MySQL server, and execute the SQL scripts inside:

```text
sql/analysis/
```

### Step 9: Run Python Analysis

Execute the Python analysis scripts from the project root directory:

```bash
python python_analysis/01_database_connection.py
```

```bash
python python_analysis/02_load_sales_data.py
```

```bash
python python_analysis/03_business_analysis.py
```

```bash
python python_analysis/04_create_visualizations.py
```

### Step 10: Launch the Streamlit Dashboard

```bash
python -m streamlit run app.py
```

### Step 11: Open the Power BI Dashboard

Open the Power BI project file in Power BI Desktop and connect it to the MySQL database if required.

## 17. Data Quality and Validation

Data quality is an important part of this project.

The following checks are included in the analytical workflow:

- Dataset shape validation.
- Missing value inspection.
- Duplicate record checking.
- Data type validation.
- Date column validation.
- Numerical column validation.
- Sales and profit consistency checks.
- Database record count validation.

These checks help improve the reliability of the analysis and reduce errors in business reporting.

## 18. Limitations

- The project uses the Sample Superstore dataset, which represents sample retail transactions rather than a live business database.
- Business findings are limited to the information available in the dataset.
- The analysis is descriptive and does not establish causal relationships.
- Business recommendations should be validated against actual business conditions before implementation.

## 19. Future Enhancements

Potential improvements include:

- Automated data ingestion pipelines.
- Scheduled database updates.
- Advanced customer segmentation.
- Customer lifetime value analysis.
- Sales forecasting.
- Profitability prediction.
- Automated business performance reports.
- Cloud database integration.
- Dashboard deployment.
- Real-time business monitoring.

## 20. Conclusion

The Business Sales & Revenue Intelligence project demonstrates an end-to-end data analytics workflow, from raw data processing and database management to business analysis and interactive visualization.

By integrating MySQL, SQL, Python, Streamlit, and Power BI, the project transforms retail transaction data into meaningful business information.

It demonstrates practical skills in data cleaning, database management, SQL querying, exploratory data analysis, KPI development, data visualization, and business intelligence reporting.

The solution provides a foundation for data-driven business decisions and demonstrates the application of data analytics tools to real-world business problems.

---

## Author

**Name:** PANDIYAN M

**GitHub:** https://github.com/PANDIYAN04

**LinkedIn:** https://www.linkedin.com/in/pandiyan-m04

---

*If you find this project useful, feel free to explore the repository and share your feedback.*
