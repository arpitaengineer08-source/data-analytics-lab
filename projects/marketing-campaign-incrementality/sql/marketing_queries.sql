-- Load generated CSVs into DuckDB as campaign_users and experiment_users.

-- Channel-level performance
SELECT channel,
       COUNT(DISTINCT user_id) AS users,
       SUM(converted) AS conversions,
       ROUND(AVG(converted),4) AS conversion_rate,
       ROUND(SUM(allocated_cost),2) AS spend,
       ROUND(SUM(revenue),2) AS attributed_revenue,
       ROUND(SUM(allocated_cost)/NULLIF(SUM(converted),0),2) AS cpa,
       ROUND(SUM(revenue)/NULLIF(SUM(allocated_cost),0),3) AS roas
FROM campaign_users
GROUP BY channel ORDER BY roas DESC;

-- Treatment and control conversion rates
SELECT treatment,
       COUNT(*) AS assigned_users,
       SUM(converted) AS conversions,
       AVG(converted) AS conversion_rate
FROM experiment_users
GROUP BY treatment ORDER BY treatment;

-- Revenue distribution by channel
SELECT channel,
       quantile_cont(revenue,0.5) AS median_revenue_per_user,
       quantile_cont(revenue,0.9) AS p90_revenue_per_user
FROM campaign_users GROUP BY channel ORDER BY channel;
