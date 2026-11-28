
-- =====================================================
-- FILE 06: TIME SERIES ANALYSIS
-- =====================================================

USE sales_intelligence;


-- 1. Daily Sales Trends

SELECT
    DATE(order_date) AS sales_date,
    ROUND(SUM(sales), 2) AS daily_revenue,
    ROUND(SUM(profit), 2) AS daily_profit
FROM sales
GROUP BY DATE(order_date)
ORDER BY sales_date;


-- 2. Monthly Sales Trends

SELECT
    YEAR(order_date) AS sales_year,
    MONTH(order_date) AS sales_month,
    ROUND(SUM(sales), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM sales
GROUP BY YEAR(order_date), MONTH(order_date)
ORDER BY sales_year, sales_month;


-- 3. Quarterly Sales Analysis

SELECT
    YEAR(order_date) AS sales_year,
    QUARTER(order_date) AS sales_quarter,
    ROUND(SUM(sales), 2) AS quarterly_revenue,
    ROUND(SUM(profit), 2) AS quarterly_profit
FROM sales
GROUP BY YEAR(order_date), QUARTER(order_date)
ORDER BY sales_year, sales_quarter;


-- 4. Yearly Sales Growth

WITH yearly_sales AS (
    SELECT
        YEAR(order_date) AS sales_year,
        SUM(sales) AS revenue
    FROM sales
    GROUP BY YEAR(order_date)
),
growth AS (
    SELECT
        sales_year,
        revenue,
        LAG(revenue) OVER (
            ORDER BY sales_year
        ) AS previous_year_revenue
    FROM yearly_sales
)
SELECT
    sales_year,
    ROUND(revenue, 2) AS yearly_revenue,
    ROUND(previous_year_revenue, 2) AS previous_year_revenue,
    ROUND(
        (revenue - previous_year_revenue) /
        NULLIF(previous_year_revenue, 0) * 100,
        2
    ) AS yoy_growth_pct
FROM growth
ORDER BY sales_year;


-- 5. Month-over-Month Growth

WITH monthly_sales AS (
    SELECT
        DATE_FORMAT(order_date, '%Y-%m-01') AS sales_month,
        SUM(sales) AS revenue
    FROM sales
    GROUP BY DATE_FORMAT(order_date, '%Y-%m-01')
),
monthly_growth AS (
    SELECT
        sales_month,
        revenue,
        LAG(revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue
    FROM monthly_sales
)
SELECT
    sales_month,
    ROUND(revenue, 2) AS monthly_revenue,
    ROUND(previous_month_revenue, 2) AS previous_month_revenue,
    ROUND(
        (revenue - previous_month_revenue) /
        NULLIF(previous_month_revenue, 0) * 100,
        2
    ) AS mom_growth_pct
FROM monthly_growth
ORDER BY sales_month;


-- 6. Seasonal Sales Analysis

SELECT
    MONTH(order_date) AS month_number,
    MONTHNAME(order_date) AS month_name,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY MONTH(order_date), MONTHNAME(order_date)
ORDER BY month_number;


-- 7. Monthly Profit Trends

SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM sales
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY sales_month;


-- 8. Quarterly Profitability Analysis

SELECT
    YEAR(order_date) AS sales_year,
    QUARTER(order_date) AS sales_quarter,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM sales
GROUP BY YEAR(order_date), QUARTER(order_date)
ORDER BY sales_year, sales_quarter;
