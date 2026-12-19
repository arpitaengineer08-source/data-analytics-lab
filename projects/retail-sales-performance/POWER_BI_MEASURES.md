# Power BI Dashboard — Build Guide

Import `outputs/cleaned_sales.csv` as **Sales**. Set InvoiceDate to Date/Time, Quantity to Whole Number, UnitPrice and Revenue to Decimal Number, CustomerID to Whole Number (nullable). Create a Calendar table and relate Calendar[Date] to a date-only InvoiceDate key.

## DAX measures
```DAX
Gross Sales = SUM(Sales[Revenue])
Orders = DISTINCTCOUNT(Sales[InvoiceNo])
Units Sold = SUM(Sales[Quantity])
Identified Customers = DISTINCTCOUNT(Sales[CustomerID])
Average Order Value = DIVIDE([Gross Sales], [Orders])
Sales per Customer = DIVIDE([Gross Sales], [Identified Customers])
Gross Sales MoM % =
VAR PreviousMonth = CALCULATE([Gross Sales], DATEADD('Calendar'[Date], -1, MONTH))
RETURN DIVIDE([Gross Sales] - PreviousMonth, PreviousMonth)
UK Gross Sales = CALCULATE([Gross Sales], Sales[Country] = "United Kingdom")
UK Sales Share = DIVIDE([UK Gross Sales], [Gross Sales])
```

## Report pages
1. Executive overview: KPI cards, monthly trend, date/country slicers.
2. Geography: country sales, UK share, orders and customers.
3. Products: top StockCode by sales and units; exclude service/charge codes for merchandise-only decisions.
4. Customer value: RFM segment counts, monetary value and recency/frequency distributions.

The Sales table is a positive-sales view after duplicate removal. It excludes returns/cancellations and is not net revenue or profit. Customer measures count identified CustomerIDs only.