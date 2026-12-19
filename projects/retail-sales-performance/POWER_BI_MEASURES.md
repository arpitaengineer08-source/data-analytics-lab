# Power BI — model and DAX starter

Import `outputs/cleaned_sales.csv` as `Sales`. Create a calendar table and relate its date-only key to the invoice date.

```DAX
Gross Sales = SUM(Sales[Revenue])
Orders = DISTINCTCOUNT(Sales[InvoiceNo])
Units Sold = SUM(Sales[Quantity])
Customers = DISTINCTCOUNT(Sales[CustomerID])
Average Order Value = DIVIDE([Gross Sales], [Orders])
Sales per Customer = DIVIDE([Gross Sales], [Customers])
Gross Sales MoM % =
VAR PreviousMonth = CALCULATE([Gross Sales], DATEADD('Calendar'[Date], -1, MONTH))
RETURN DIVIDE([Gross Sales] - PreviousMonth, PreviousMonth)
```

## Suggested report pages
1. Executive overview: Gross Sales, Orders, Customers, AOV, monthly trend.
2. Geography: sales by country, orders, customers, UK vs non-UK.
3. Products: top StockCodes by revenue and units; exclude service/charge codes for merchandise decisions.
4. Customer value: RFM segments and recency/frequency/monetary distributions.

## Metric warning
The supplied sales CSV excludes cancellations, negative quantities, non-positive unit prices, and invalid dates. It is not net revenue. Keep returns/cancellations separate.
