-- Load generated daily channel data as marketing_daily first.
-- Example: CREATE TABLE marketing_daily AS SELECT * FROM read_csv_auto('marketing_daily.csv');

-- Channel-level funnel and unit economics
SELECT channel,
       SUM(visits) AS visits,
       SUM(signups) AS signups,
       SUM(purchases) AS purchases,
       ROUND(100.0 * SUM(signups) / NULLIF(SUM(visits), 0), 2) AS visit_to_signup_pct,
       ROUND(100.0 * SUM(purchases) / NULLIF(SUM(signups), 0), 2) AS signup_to_purchase_pct,
       ROUND(SUM(spend) / NULLIF(SUM(purchases), 0), 2) AS cost_per_acquisition,
       ROUND(SUM(revenue) / NULLIF(SUM(spend), 0), 2) AS attributed_roas
FROM marketing_daily
GROUP BY channel
ORDER BY attributed_roas DESC;

-- Monthly channel performance
SELECT date_trunc('month', date) AS month, channel,
       SUM(visits) AS visits, SUM(purchases) AS purchases,
       ROUND(SUM(revenue), 2) AS attributed_revenue,
       ROUND(SUM(spend), 2) AS spend
FROM marketing_daily
GROUP BY 1, 2
ORDER BY 1, 2;

-- Overall funnel totals
SELECT SUM(visits) AS visits,
       SUM(signups) AS signups,
       SUM(purchases) AS purchases,
       ROUND(100.0 * SUM(signups) / NULLIF(SUM(visits), 0), 2) AS visit_to_signup_pct,
       ROUND(100.0 * SUM(purchases) / NULLIF(SUM(signups), 0), 2) AS signup_to_purchase_pct
FROM marketing_daily;
