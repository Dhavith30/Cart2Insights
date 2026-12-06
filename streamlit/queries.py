KPI_QUERY = """
SELECT
    COUNT(DISTINCT order_id) AS total_orders,
    COUNT(DISTINCT customer_unique_id) AS total_customers,
    ROUND(SUM(total_order_value), 2) AS total_revenue,
    ROUND(AVG(total_order_value), 2) AS avg_order_value,
    ROUND(AVG(review_score), 2) AS avg_review_score
FROM features_order_summary
"""

TOTAL_SELLERS_QUERY = """
SELECT COUNT(DISTINCT seller_id) AS total_sellers FROM sellers
"""

MONTHLY_REVENUE_QUERY = """
SELECT
    DATE_FORMAT(order_purchase_timestamp, '%Y-%m') AS month,
    COUNT(DISTINCT order_id) AS orders,
    ROUND(SUM(total_order_value), 2) AS revenue
FROM features_order_summary
WHERE order_purchase_timestamp IS NOT NULL
GROUP BY month
ORDER BY month
"""

TOP_CATEGORIES_QUERY = """
SELECT
    pr.product_category_name_english AS category,
    COUNT(DISTINCT oi.order_id) AS total_orders,
    ROUND(SUM(oi.price), 2) AS revenue
FROM order_items oi
JOIN products pr ON oi.product_id = pr.product_id
GROUP BY pr.product_category_name_english
ORDER BY revenue DESC
LIMIT 10
"""

STATE_SALES_QUERY = """
SELECT
    customer_state AS state,
    COUNT(DISTINCT order_id) AS total_orders,
    ROUND(SUM(total_order_value), 2) AS revenue
FROM features_order_summary
WHERE customer_state IS NOT NULL
GROUP BY customer_state
ORDER BY revenue DESC
LIMIT 10
"""

CUSTOMER_TYPE_QUERY = """
SELECT
    CASE WHEN is_repeat_customer = 1 THEN 'Repeat Customer' ELSE 'New Customer' END AS customer_type,
    COUNT(*) AS customer_count,
    ROUND(AVG(customer_total_spending), 2) AS avg_spending
FROM features_customer_summary
GROUP BY is_repeat_customer
"""

TOP_CUSTOMERS_QUERY = """
SELECT
    customer_unique_id,
    customer_order_count,
    ROUND(customer_total_spending, 2) AS total_spending
FROM features_customer_summary
ORDER BY customer_total_spending DESC
LIMIT 10
"""

TOP_SELLERS_QUERY = """
SELECT
    seller_id,
    seller_order_count,
    ROUND(seller_revenue, 2) AS revenue
FROM features_seller_summary
ORDER BY seller_revenue DESC
LIMIT 10
"""

DELIVERY_STATUS_QUERY = """
SELECT
    delivery_status,
    COUNT(*) AS order_count,
    ROUND(AVG(delivery_days), 1) AS avg_delivery_days,
    ROUND(AVG(review_score), 2) AS avg_review_score
FROM features_order_summary
WHERE order_status = 'delivered'
GROUP BY delivery_status
"""

REVIEW_DIST_QUERY = """
SELECT
    review_score,
    COUNT(*) AS count
FROM features_order_summary
WHERE review_score IS NOT NULL
GROUP BY review_score
ORDER BY review_score
"""
