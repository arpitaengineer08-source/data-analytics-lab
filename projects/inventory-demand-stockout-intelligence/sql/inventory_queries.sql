-- Load generated data:
-- CREATE TABLE products AS SELECT * FROM read_csv_auto('data/products.csv');
-- CREATE TABLE daily_demand AS SELECT * FROM read_csv_auto('data/daily_demand.csv');

-- SKU demand profile and value contribution
SELECT p.sku, p.category, p.unit_price,
       AVG(d.units_sold) AS avg_daily_units,
       STDDEV_SAMP(d.units_sold) AS daily_demand_std,
       SUM(d.units_sold) AS units_sold,
       SUM(d.units_sold*p.unit_price) AS estimated_sales_value
FROM products p JOIN daily_demand d USING (sku)
GROUP BY p.sku, p.category, p.unit_price
ORDER BY estimated_sales_value DESC;

-- Category demand and value
SELECT p.category, SUM(d.units_sold) AS units_sold,
       ROUND(SUM(d.units_sold*p.unit_price),2) AS estimated_sales_value
FROM products p JOIN daily_demand d USING (sku)
GROUP BY p.category ORDER BY estimated_sales_value DESC;

-- Demand variability: coefficient of variation
WITH x AS (
 SELECT sku, AVG(units_sold) avg_demand, STDDEV_SAMP(units_sold) demand_std
 FROM daily_demand GROUP BY sku
)
SELECT sku, avg_demand, demand_std,
       demand_std/NULLIF(avg_demand,0) AS coefficient_of_variation
FROM x ORDER BY coefficient_of_variation DESC;
