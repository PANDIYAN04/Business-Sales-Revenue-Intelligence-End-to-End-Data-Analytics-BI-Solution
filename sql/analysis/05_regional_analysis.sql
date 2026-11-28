
-- =====================================================
-- FILE 05: REGIONAL ANALYSIS
-- =====================================================

USE sales_intelligence;


-- 1. Regional Revenue Comparison

SELECT
    region,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY region
ORDER BY total_revenue DESC;


-- 2. Regional Profit Comparison

SELECT
    region,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY region
ORDER BY total_profit DESC;


-- 3. State-wise Sales Analysis

SELECT
    state,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY state
ORDER BY total_revenue DESC;


-- 4. City-wise Sales Analysis

SELECT
    city,
    state,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY city, state
ORDER BY total_revenue DESC;


-- 5. Regional Category Performance

SELECT
    region,
    category,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY region, category
ORDER BY region, total_revenue DESC;


-- 6. Regional Discount Analysis

SELECT
    region,
    ROUND(AVG(discount) * 100, 2) AS average_discount_pct,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY region
ORDER BY average_discount_pct DESC;


-- 7. Top 10 States by Revenue

SELECT
    state,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY state
ORDER BY total_revenue DESC
LIMIT 10;


-- 8. Regional Profit Margin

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
ORDER BY profit_margin DESC;
