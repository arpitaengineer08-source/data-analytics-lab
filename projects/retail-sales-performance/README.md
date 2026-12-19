# Retail Sales Performance Analysis

An end-to-end retail analytics case study using the **UCI Online Retail** transactional dataset. The goal is to turn invoice-level data into clear commercial metrics and reproducible insights.

> **Status:** Analysis pipeline and SQL queries are provided. Run the project against the source dataset before publishing numeric findings. No results are fabricated in this repository.

## Business questions

1. How does revenue change over time?
2. Which countries contribute the most revenue?
3. Which products generate the highest sales?
4. How concentrated is revenue across customers?
5. Which customers appear most valuable under a simple RFM framework?

## Dataset

- **Source:** [UCI Machine Learning Repository — Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail)
- **Publisher:** UCI Machine Learning Repository
- **Data:** UK-based online retailer transactions, December 2010–December 2011.
- **Expected file:** `data/Online Retail.xlsx` (download and extract the source archive if needed).
- Review the dataset page for the current licence and terms before redistribution. The raw dataset is intentionally not committed here.

Expected columns include `InvoiceNo`, `StockCode`, `Description`, `Quantity`, `InvoiceDate`, `UnitPrice`, `CustomerID`, and `Country`.

## Methodology

1. Load the Excel source and inspect shape, types, missing values, and duplicates.
2. Normalize column names and parse invoice dates.
3. Remove exact duplicate rows.
4. Exclude cancelled invoices (invoice numbers beginning with `C`) and rows with non-positive quantity or unit price for the primary sales analysis.
5. Calculate line revenue as `Quantity × UnitPrice`.
6. Produce monthly, country, product, and customer summaries.
7. Calculate recency, frequency, and monetary value using the latest observed invoice date as the reference date.
8. Query the cleaned output using DuckDB SQL.

**Important:** The positive-sales view excludes returns/cancellations; it is not a net-revenue accounting view. Document return treatment separately if building financial reporting from this dataset.

## Project structure

```text
retail-sales-performance/
├── README.md
├── requirements.txt
├── src/
│   └── analyze_retail.py
├── sql/
│   └── analysis.sql
└── outputs/              # generated locally; not committed
```

## Run locally

From the repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux:
source .venv/bin/activate
pip install -r projects/retail-sales-performance/requirements.txt
```

Download the source workbook from UCI and place it at `data/Online Retail.xlsx` in the repository root. Then run:

```bash
python projects/retail-sales-performance/src/analyze_retail.py --input "data/Online Retail.xlsx"
```

The script writes cleaned data and summary CSVs under `projects/retail-sales-performance/outputs/`, plus PNG charts. It prints the key data-quality counts and headline metrics to the terminal.

### SQL analysis

After running the Python pipeline, open `projects/retail-sales-performance/sql/analysis.sql` in DuckDB (CLI or a SQL client with DuckDB support). The queries read the generated `cleaned_sales.csv` using a path relative to the repository root; adjust the path if you run them from another working directory.

## Outputs

- `cleaned_sales.csv` — validated positive-sales line items
- `monthly_revenue.csv` — monthly revenue and order count
- `country_revenue.csv` — country-level revenue
- `top_products.csv` — product revenue ranking
- `customer_rfm.csv` — customer recency, frequency, and monetary metrics
- `monthly_revenue.png`, `top_countries.png`, `top_products.png` — charts

## Interpretation checklist

When reviewing results, distinguish:
- order count from line-item count;
- gross sales in this filtered view from net revenue after returns;
- customer frequency (distinct invoices) from quantity purchased;
- product descriptions from stable stock codes;
- observed associations from causal explanations.

## Next improvements

- Add a Power BI dashboard with a documented metric dictionary.
- Compare gross sales with a separate returns/cancellations analysis.
- Add cohort retention and repeat-purchase analysis.
- Add automated tests for cleaning rules and KPI calculations.
