-- Highest-value customers
SELECT CustomerID, orders, revenue, segment, estimated_12m_clv
FROM customer_360
ORDER BY revenue DESC
LIMIT 20;

-- Segment-level revenue contribution
SELECT
    segment,
    customers,
    revenue,
    ROUND(100.0 * revenue / SUM(revenue) OVER (), 2) AS revenue_share_pct
FROM customer_segment_summary
ORDER BY revenue DESC;

-- Customers with inactivity risk
SELECT CustomerID, recency_days, orders, revenue, segment
FROM customer_360
WHERE segment IN ('At Risk', 'Hibernating')
ORDER BY recency_days DESC, revenue DESC;

-- Repeat purchase rate
SELECT * FROM repeat_purchase_summary;
