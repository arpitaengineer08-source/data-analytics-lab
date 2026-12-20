-- Load the downloaded file into DuckDB:
-- CREATE TABLE indicators AS SELECT * FROM read_csv_auto('data/world_bank_indicators.csv');

-- Latest available observation per country and indicator coverage
WITH ranked AS (
 SELECT *, ROW_NUMBER() OVER(PARTITION BY country_code ORDER BY year DESC) AS rn
 FROM indicators
 WHERE gdp_per_capita_usd IS NOT NULL AND internet_users_pct IS NOT NULL
)
SELECT country, year, gdp_per_capita_usd, population,
       internet_users_pct, unemployment_pct
FROM ranked WHERE rn=1 ORDER BY gdp_per_capita_usd DESC;

-- Annual selected-country averages (not population weighted)
SELECT year, COUNT(DISTINCT country_code) AS countries_reporting,
       AVG(gdp_per_capita_usd) AS mean_gdp_per_capita_usd,
       AVG(internet_users_pct) AS mean_internet_users_pct
FROM indicators
GROUP BY year ORDER BY year;

-- Missingness by indicator
SELECT COUNT(*) AS country_year_rows,
       COUNT(*)-COUNT(gdp_per_capita_usd) AS missing_gdp,
       COUNT(*)-COUNT(population) AS missing_population,
       COUNT(*)-COUNT(internet_users_pct) AS missing_internet,
       COUNT(*)-COUNT(unemployment_pct) AS missing_unemployment
FROM indicators;
