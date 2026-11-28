
-- =====================================================
-- BUSINESS SALES & REVENUE INTELLIGENCE DASHBOARD
-- FILE 01: BASIC BUSINESS ANALYSIS
-- Database: sales_intelligence
-- Table: sales
-- =====================================================

USE sales_intelligence;


-- 1. Total Revenue

SELECT
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales;


-- 2. Total Profit

SELECT
    ROUND(SUM(profit), 2) AS total_profit
FROM sales;


-- 3. Total Orders

SELECT
    COUNT(DISTINCT order_id) AS total_orders
FROM sales;


-- 4. Total Customers

SELECT
    COUNT(DISTINCT customer_id) AS total_customers
FROM sales;


-- 5. Total Quantity Sold

SELECT
    SUM(quantity) AS total_quantity
FROM sales;


-- 6. Category-wise Revenue

SELECT
    category,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 7. Regional Revenue

SELECT
    region,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;


-- 8. Top 10 Customers by Revenue

SELECT
    customer_id,
    customer_name,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_revenue DESC
LIMIT 10;


-- 9. Top 10 Products by Revenue

SELECT
    product_id,
    product_name,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY product_id, product_name
ORDER BY total_revenue DESC
LIMIT 10;


-- 10. Product-level Sales and Profit Analysis

SELECT
    product_id,
    product_name,
    category,
    sub_category,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY
    product_id,
    product_name,
    category,
    sub_category
ORDER BY total_revenue DESC
LIMIT 20;
