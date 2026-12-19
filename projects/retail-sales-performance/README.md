# Retail Sales Performance Analysis

An end-to-end case study using the UCI Online Retail transaction workbook. The analysis covers data quality, commercial KPIs, time trends, geography, product performance and customer RFM segmentation.

## Validated results from the supplied workbook
- 541,909 raw rows; 5,268 exact duplicates removed.
- 524,878 positive-sales rows retained after 11,763 exclusions.
- **£10,642,110.80** positive-line gross sales (not net revenue or profit).
- 19,960 distinct invoices; 4,338 identified customers; 38 countries.
- UK contributes approximately 84.6% of included gross sales.
- November 2011 is the strongest observed month (£1,503,866.78); December is incomplete (data ends Dec 9).

See [FINDINGS.md](FINDINGS.md) for customer segments, interpretation, recommendations and limitations.

## Source and reproducibility
Source: [UCI Online Retail](https://archive.ics.uci.edu/dataset/352/online+retail). Download and extract the workbook to `data/Online Retail.xlsx` at repository root. Install requirements and run:

```bash
pip install -r projects/retail-sales-performance/requirements.txt
python projects/retail-sales-performance/src/analyze_retail.py --input "data/Online Retail.xlsx"
```

The pipeline generates cleaned line items, monthly/country/product summaries, customer RFM output, a segment summary, and PNG charts. Checked-in summary CSVs are validated against the workbook supplied for this project.

## Power BI
Use generated `outputs/cleaned_sales.csv` as the Sales table. See [POWER_BI_MEASURES.md](POWER_BI_MEASURES.md) for DAX measures and report-page guidance. A PBIX dashboard is not included in this repository yet.
