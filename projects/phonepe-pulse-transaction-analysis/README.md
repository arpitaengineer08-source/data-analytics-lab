# PhonePe Pulse — Transaction Analytics

**Case study · Python · SQL · Exploratory Data Analysis · Visualization**

An analytics case study built around the public PhonePe Pulse dataset. The goal is to explore the geographic and temporal patterns in digital payment activity and communicate the findings through clear KPI summaries and visualizations.

## Business questions
- How do transaction count and transaction value evolve by quarter and year?
- Which states and districts contribute the largest transaction activity?
- How does the mix of transaction categories vary geographically?
- Which regions show faster growth or weaker activity?

## Suggested analysis workflow
1. Parse the public JSON files into a consistent tabular structure.
2. Validate year, quarter, state, district, transaction count and amount fields.
3. Build state-, district- and time-level summary tables.
4. Write SQL queries for ranking, growth and contribution analysis.
5. Visualize transaction volume, value, category mix and geographic distribution.

## Normalized analytical schema
The accompanying SQL expects a table named `pulse_transactions` with columns:
`year`, `quarter`, `state`, `district`, `transaction_type`, `transaction_count`, `transaction_amount`.

The public dataset's measures and category definitions should be preserved during parsing. Do not interpret transaction amount as revenue or profit.

## SQL
Run `sql/phonepe_analysis.sql` after loading the normalized table into DuckDB or another SQL database.

## Data source
[PhonePe Pulse open data repository](https://github.com/PhonePe/pulse). Follow its license and attribution requirements when redistributing data or derived assets.

## Limitations
The dataset describes reported PhonePe Pulse aggregates, not all digital payments in India. Geographic coverage, category definitions and reporting periods may affect comparisons. Growth rankings should compare equivalent periods.
