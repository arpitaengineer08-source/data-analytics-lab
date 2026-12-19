# Power BI Dashboard — Retail Performance

This folder contains the semantic-model measures and dashboard specification for a Power BI report. The Python pipeline generates the CSV files locally; import `cleaned_sales.csv` (or the summarized CSVs) after running the pipeline.

## Import

1. Run the Python pipeline from the repository root.
2. In Power BI Desktop, select **Get data → Text/CSV**.
3. Import `cleaned_sales.csv`.
4. Rename the table to `Sales`.
5. Set `InvoiceDate` to Date/Time, `Revenue` and `UnitPrice` to Decimal Number, `Quantity` to Whole Number, and IDs to Text.
6. Create a dedicated Date table and relate it to `Sales[InvoiceDate]` (date-only relationship recommended).

## Suggested report pages

### 1. Executive overview
- KPI cards: Gross Sales, Orders, Units Sold, Identified Customers, Average Order Value.
- Line chart: monthly gross sales.
- Bar chart: gross sales by country.
- Slicers: invoice date, country.

### 2. Product performance
- Top 10 products by gross sales.
- Units sold by product.
- Matrix: StockCode, Description, Units Sold, Gross Sales.

### 3. Customer performance
- Customer gross sales and order frequency.
- RFM table with recency, frequency, and monetary value.
- Clearly label RFM as descriptive segmentation input, not a prediction of future value.

## DAX measures

See [measures.dax](measures.dax). These measures are designed for the positive-sales extract. Because cancellations and non-positive rows are excluded upstream, Gross Sales is not net revenue after returns.

## Design guidance

Use consistent currency formatting (GBP, because the source unit price is in sterling), descriptive titles, accessible contrast, and meaningful tooltips. Avoid pie charts with many categories. Include the data period and the positive-sales filter in the report subtitle.
