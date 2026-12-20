# FinOpsFlow — Cloud Cost Analytics

**Case study · Python · Parquet · DuckDB · SQL**

A cloud-finance analytics workflow that converts cleaned usage data into an analytical DuckDB database and answers cost-management questions across providers and services.

## Business questions
- What is the total cloud expenditure in the selected period?
- Which cloud provider contributes the most spend?
- Which services are the largest cost drivers?
- How does spend change over time, and where should a team investigate?

## Workflow
1. Convert cleaned source data into Parquet.
2. Create a DuckDB database and load the Parquet data.
3. Build analytical tables or views.
4. Query total, provider-wise and service-wise expenditure.
5. Compare query execution performance using DuckDB profiling or EXPLAIN ANALYZE.

## Expected input schema
The SQL starter expects a table or view named `cloud_usage` with:
`usage_date` (DATE), `cloud_provider` (VARCHAR), `service` (VARCHAR), and `cost` (numeric, in one consistent currency).

Map the source columns to these names in a staging view before running the queries. Do not combine currencies without conversion.

## Run
Install DuckDB (`pip install duckdb`), create a database, register or load the Parquet data as `cloud_usage`, then execute `sql/cloud_cost_analysis.sql`.

## Deliverables
- Parquet-based analytical storage
- DuckDB database and reusable SQL views
- Total, provider and service cost summaries
- Query plan / performance notes

## Interpretation and limitations
This analysis reports the costs present in the supplied usage export. It does not assume discounts, credits, taxes, commitments or currency conversions unless those fields are explicitly present and modelled. Validate billing-period completeness before comparing providers.
