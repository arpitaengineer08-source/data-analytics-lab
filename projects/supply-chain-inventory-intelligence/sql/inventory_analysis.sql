-- Load the generated daily data as inventory_daily first.
-- Example: CREATE TABLE inventory_daily AS SELECT * FROM read_csv_auto('daily_inventory.csv');

-- Monthly demand and fulfilment
SELECT date_trunc('month', date) AS month,
       SUM(demand_units) AS demand_units,
       SUM(fulfilled_units) AS fulfilled_units,
       ROUND(100.0 * SUM(fulfilled_units) / NULLIF(SUM(demand_units), 0), 2) AS fill_rate_pct
FROM inventory_daily
GROUP BY 1 ORDER BY 1;

-- SKU / warehouse demand and latest stock
WITH latest AS (
  SELECT sku, warehouse, closing_stock,
         ROW_NUMBER() OVER (PARTITION BY sku, warehouse ORDER BY date DESC) AS rn
  FROM inventory_daily
), demand AS (
  SELECT sku, warehouse, AVG(demand_units) AS avg_daily_demand,
         SUM(demand_units) AS total_demand,
         SUM(fulfilled_units) AS fulfilled_units,
         MAX(lead_time_days) AS lead_time_days
  FROM inventory_daily GROUP BY sku, warehouse
)
SELECT d.sku, d.warehouse, l.closing_stock AS current_stock,
       ROUND(d.avg_daily_demand, 2) AS avg_daily_demand,
       ROUND(l.closing_stock / NULLIF(d.avg_daily_demand, 0), 1) AS days_of_cover,
       ROUND(d.avg_daily_demand * (d.lead_time_days + 5), 0) AS reorder_point,
       ROUND(100.0 * d.fulfilled_units / NULLIF(d.total_demand, 0), 2) AS fill_rate_pct
FROM demand d JOIN latest l USING (sku, warehouse)
WHERE l.rn = 1
ORDER BY days_of_cover;
