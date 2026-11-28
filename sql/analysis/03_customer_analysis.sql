
-- =====================================================
-- FILE 03: CUSTOMER ANALYSIS
-- =====================================================

USE sales_intelligence;


-- 1. Customer Revenue Analysis

SELECT
    customer_id,
    customer_name,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_revenue DESC;


-- 2. Top 20 Customers by Revenue

SELECT
    customer_id,
    customer_name,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_revenue DESC
LIMIT 20;


-- 3. Customer Profitability Analysis

SELECT
    customer_id,
    customer_name,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_profit DESC;


-- 4. Customer Order Frequency

SELECT
    customer_id,
    customer_name,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY customer_id, customer_name
ORDER BY total_orders DESC;


-- 5. Repeat Customer Analysis

SELECT
    COUNT(*) AS repeat_customers
FROM (
    SELECT
        customer_id
    FROM sales
    GROUP BY customer_id
    HAVING COUNT(DISTINCT order_id) > 1
) AS customer_orders;


-- 6. Customer Sales Segmentation

SELECT
    customer_id,
    customer_name,
    total_revenue,
    CASE
        WHEN total_revenue >= 10000 THEN 'High Value'
        WHEN total_revenue >= 5000 THEN 'Medium Value'
        ELSE 'Low Value'
    END AS customer_segment
FROM (
    SELECT
        customer_id,
        customer_name,
        SUM(sales) AS total_revenue
    FROM sales
    GROUP BY customer_id, customer_name
) AS customer_summary
ORDER BY total_revenue DESC;


-- 7. Average Order Value (AOV)

SELECT
    ROUND(
        SUM(sales) / COUNT(DISTINCT order_id),
        2
    ) AS average_order_value
FROM sales;


-- 8. Customer Revenue Contribution

SELECT
    customer_id,
    customer_name,
    ROUND(SUM(sales), 2) AS customer_revenue,
    ROUND(
        SUM(sales) /
        (SELECT SUM(sales) FROM sales) * 100,
        2
    ) AS revenue_contribution_pct
FROM sales
GROUP BY customer_id, customer_name
ORDER BY customer_revenue DESC;
