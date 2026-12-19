# Power BI Starter Pack

This folder contains the import query, date table and DAX measures for building the native Power BI report.

## Before opening Power BI
1. Download the UCI Online Retail workbook: https://archive.ics.uci.edu/dataset/352/online+retail
2. Place it at repository-root `data/Online Retail.xlsx`.
3. Run the project pipeline from repository root:
   `pip install -r projects/retail-sales-performance/requirements.txt`
   `python projects/retail-sales-performance/src/analyze_retail.py --input "data/Online Retail.xlsx"`
4. Confirm `projects/retail-sales-performance/outputs/cleaned_sales.csv` exists.

## Import
1. Power BI Desktop → Get Data → Blank Query → Advanced Editor.
2. Paste `Power_Query.m`; change CsvPath to the full path of generated cleaned_sales.csv.
3. Rename query to **Sales** and Close & Apply.
4. Create the `Calendar` table using `Calendar.dax`.
5. Create a one-to-many relationship: Calendar[Date] → Sales[InvoiceDate] (create a date-only column in Sales if needed; see below).
6. Add measures from `Measures.dax`.

### Date-only column
In Sales, create this calculated column:
```DAX
Invoice Date = DATE ( YEAR ( Sales[InvoiceDate] ), MONTH ( Sales[InvoiceDate] ), DAY ( Sales[InvoiceDate] ) )
```
Use Calendar[Date] → Sales[Invoice Date] as the active relationship and mark Calendar as the date table.

## Suggested report layout
- **Executive Overview:** Gross Sales, Orders, AOV, Identified Customers; monthly trend; country slicer.
- **Geography:** country gross sales, orders, UK share; map or ranked bar chart.
- **Product Performance:** revenue and units by StockCode; exclude postage/manual/service codes for merchandise-only decisions.
- **Customer Value:** RFM segment distribution and monetary contribution. Customer RFM CSV is produced by the Python pipeline.

## Important metric note
Gross Sales is positive invoice-line sales (Quantity × UnitPrice), after exact duplicate removal and excluding cancelled/non-positive rows. It is not net revenue or profit. Missing CustomerID rows remain in Sales but are excluded from customer counts and RFM. The report uses historical data ending 9 December 2011.

## Native PBIX status
The source assets are ready, but a .pbix binary must be assembled and saved in Power BI Desktop. This workspace cannot run Power BI Desktop or author the proprietary PBIX container. Power BI Desktop is Windows-only; on macOS, use a Windows PC or a Windows virtual machine.
