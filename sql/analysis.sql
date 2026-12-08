-- Revenue and margin by region
SELECT
    region,
    SUM(sales) AS revenue,
    SUM(profit) AS profit,
    100.0 * SUM(profit) / NULLIF(SUM(sales), 0) AS margin_pct
FROM fact
GROUP BY region
ORDER BY revenue DESC;

-- Month-over-month revenue growth
WITH monthly AS (
    SELECT month, SUM(sales) AS revenue
    FROM fact
    GROUP BY month
),
lagged AS (
    SELECT *, LAG(revenue) OVER (ORDER BY month) AS prior
    FROM monthly
)
SELECT *, 100.0 * (revenue - prior) / NULLIF(prior, 0) AS growth_pct
FROM lagged;

-- Join order totals to customer summary
WITH orders AS (
    SELECT customer_id, order_id, SUM(sales) AS order_sales
    FROM fact
    GROUP BY customer_id, order_id
),
customers AS (
    SELECT customer_id, COUNT(*) AS order_count
    FROM orders
    GROUP BY customer_id
)
SELECT o.order_id, o.order_sales, c.order_count
FROM orders o
JOIN customers c ON o.customer_id = c.customer_id
LIMIT 20;
