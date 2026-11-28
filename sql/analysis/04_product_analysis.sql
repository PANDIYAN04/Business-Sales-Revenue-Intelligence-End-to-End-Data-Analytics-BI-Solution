
-- =====================================================
-- FILE 04: PRODUCT ANALYSIS
-- =====================================================

USE sales_intelligence;


-- 1. Category Performance

SELECT
    category,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY category
ORDER BY total_revenue DESC;


-- 2. Sub-category Performance

SELECT
    category,
    sub_category,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY category, sub_category
ORDER BY total_profit DESC;


-- 3. Top 10 Products by Sales

SELECT
    product_id,
    product_name,
    ROUND(SUM(sales), 2) AS total_sales
FROM sales
GROUP BY product_id, product_name
ORDER BY total_sales DESC
LIMIT 10;


-- 4. Top 10 Products by Profit

SELECT
    product_id,
    product_name,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY product_id, product_name
ORDER BY total_profit DESC
LIMIT 10;


-- 5. Bottom 10 Products by Profit

SELECT
    product_id,
    product_name,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY product_id, product_name
ORDER BY total_profit ASC
LIMIT 10;


-- 6. Product Discount Analysis

SELECT
    category,
    sub_category,
    ROUND(AVG(discount) * 100, 2) AS average_discount_pct,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit
FROM sales
GROUP BY category, sub_category
ORDER BY average_discount_pct DESC;


-- 7. Product Quantity Analysis

SELECT
    product_id,
    product_name,
    SUM(quantity) AS total_quantity,
    ROUND(SUM(sales), 2) AS total_revenue
FROM sales
GROUP BY product_id, product_name
ORDER BY total_quantity DESC
LIMIT 10;


-- 8. Product Profit Margin Analysis

SELECT
    product_id,
    product_name,
    ROUND(SUM(sales), 2) AS total_revenue,
    ROUND(SUM(profit), 2) AS total_profit,
    ROUND(
        SUM(profit) / NULLIF(SUM(sales), 0) * 100,
        2
    ) AS profit_margin
FROM sales
GROUP BY product_id, product_name
HAVING SUM(sales) > 0
ORDER BY profit_margin DESC
LIMIT 20;
