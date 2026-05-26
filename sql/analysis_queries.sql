-- DecodeLabs Project 3: SQL Data Analysis
-- Dataset: ecommerce order transactions

-- 01. Preview the first orders
SELECT
    order_id,
    order_date,
    customer_id,
    product,
    quantity,
    unit_price,
    total_price,
    order_status
FROM orders
ORDER BY order_date
LIMIT 10;

-- 02. Dataset size and core quality checks
SELECT
    COUNT(*) AS total_orders,
    COUNT(DISTINCT order_id) AS unique_orders,
    COUNT(DISTINCT customer_id) AS unique_customers,
    MIN(order_date) AS first_order_date,
    MAX(order_date) AS last_order_date,
    SUM(CASE WHEN coupon_code = 'NO_COUPON' THEN 1 ELSE 0 END) AS orders_without_coupon
FROM orders;

-- 03. Revenue and volume by product
SELECT
    product,
    COUNT(*) AS orders,
    SUM(quantity) AS units_sold,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM orders
GROUP BY product
ORDER BY revenue DESC;

-- 04. Order status performance
SELECT
    order_status,
    COUNT(*) AS orders,
    ROUND(SUM(total_price), 2) AS gross_revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM orders
GROUP BY order_status
ORDER BY orders DESC;

-- 05. Delivered and shipped revenue only
SELECT
    product,
    COUNT(*) AS completed_orders,
    ROUND(SUM(total_price), 2) AS completed_revenue
FROM orders
WHERE order_status IN ('Delivered', 'Shipped')
GROUP BY product
ORDER BY completed_revenue DESC;

-- 06. Referral source performance
SELECT
    referral_source,
    COUNT(*) AS orders,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM orders
GROUP BY referral_source
ORDER BY revenue DESC;

-- 07. Coupon performance
SELECT
    coupon_code,
    COUNT(*) AS orders,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM orders
GROUP BY coupon_code
ORDER BY revenue DESC;

-- 08. Monthly revenue trend
SELECT
    strftime('%Y-%m', order_date) AS order_month,
    COUNT(*) AS orders,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM orders
GROUP BY strftime('%Y-%m', order_date)
ORDER BY order_month;

-- 09. High-value orders
SELECT
    order_id,
    order_date,
    customer_id,
    product,
    quantity,
    unit_price,
    total_price,
    payment_method,
    referral_source
FROM orders
WHERE total_price >= 2000
ORDER BY total_price DESC
LIMIT 25;

-- 10. Payment method analysis
SELECT
    payment_method,
    COUNT(*) AS orders,
    ROUND(SUM(total_price), 2) AS revenue,
    ROUND(AVG(total_price), 2) AS average_order_value
FROM orders
GROUP BY payment_method
ORDER BY revenue DESC;

