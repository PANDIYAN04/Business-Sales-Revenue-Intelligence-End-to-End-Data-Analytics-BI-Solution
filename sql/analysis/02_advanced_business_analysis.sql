
-- =====================================================
-- FILE 02: ADVANCED BUSINESS ANALYSIS
-- =====================================================

USE sales_intelligence;


-- 1. Category-wise Revenue, Profit and Profit Margin

SELECT
    category,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 2. Sub-category-wise Profitability

SELECT
    sub_category,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM sales
GROUP BY sub_category
ORDER BY total_profit DESC;


-- 3. Monthly Revenue and Profit Trends

SELECT
    DATE_FORMAT(order_date, '%Y-%m') AS sales_month,
    ROUND(SUM(sales), 2) AS monthly_revenue,
    ROUND(SUM(profit), 2) AS monthly_profit
FROM sales
GROUP BY DATE_FORMAT(order_date, '%Y-%m')
ORDER BY sales_month;


-- 4. Yearly Revenue and Profit Trends

SELECT
    YEAR(order_date) AS sales_year,
    ROUND(SUM(sales), 2) AS yearly_revenue,
    ROUND(SUM(profit), 2) AS yearly_profit
FROM sales
GROUP BY YEAR(order_date)
ORDER BY sales_year;


-- 5. Regional Profitability Analysis

SELECT
    region,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM sales
GROUP BY region
ORDER BY total_profit DESC;


-- 6. Discount Impact on Profit

SELECT
    CASE
        WHEN discount = 0 THEN 'No Discount'
        WHEN discount <= 0.20 THEN 'Low Discount'
        WHEN discount <= 0.40 THEN 'Medium Discount'
        ELSE 'High Discount'
    END AS discount_category,
    COUNT(*) AS transaction_count,
    ROUND(AVG(discount) * 100, 2) AS average_discount_pct,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(profit), 2) AS average_profit
FROM sales
GROUP BY discount_category
ORDER BY average_discount_pct;


-- 7. Top 10 Products by Profit

SELECT
    product_id,
    product_name,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY product_id, product_name
ORDER BY total_profit DESC
LIMIT 10;


-- 8. Bottom 10 Products by Profit

SELECT
    product_id,
    product_name,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY product_id, product_name
ORDER BY total_profit ASC
LIMIT 10;


-- 9. Shipping Mode Performance

SELECT
    ship_mode,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(AVG(DATEDIFF(ship_date, order_date)), 2)
        AS average_shipping_days
FROM sales
GROUP BY ship_mode
ORDER BY total_revenue DESC;


-- 10. Customer Segment Performance

SELECT
    segment,
    COUNT(DISTINCT customer_id) AS total_customers,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY segment
ORDER BY total_revenue DESC;
