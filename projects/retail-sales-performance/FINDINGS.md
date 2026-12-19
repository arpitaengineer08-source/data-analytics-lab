# Validated Findings & Business Recommendations

## Dataset and cleaning
The supplied UCI Online Retail workbook contains **541,909** rows and 8 columns. Exact deduplication removed **5,268** rows, leaving **536,641**. The primary positive-sales view retains **524,878** lines after excluding cancelled invoices, non-positive quantities/prices and invalid dates (11,763 rows excluded after deduplication).

## Headline KPIs
- Positive-line gross sales: **£10,642,110.80** (not net revenue or profit).
- Distinct invoices: **19,960**.
- Identified customers: **4,338**.
- Countries represented: **38**.
- Average invoice value: **£533.17**.
- **132,186** positive-sales rows have no CustomerID; customer-level analysis excludes them.

## Commercial findings
- United Kingdom sales are **£9,001,744.09**, approximately **84.6%** of included positive-line gross sales.
- November 2011 is the strongest observed month: **£1,503,866.78** across 2,769 invoices.
- December 2011 is incomplete: the source data ends on December 9.
- The highest-revenue code is DOTCOM POSTAGE (**£206,248.77**), a service/charge line, not merchandise. Exclude postage/manual/service codes from merchandising decisions.
- RFM segmentation covers 4,338 identified customers: 941 Champions (£5,741,913.58), 999 Loyal (£1,493,228.74), 663 At Risk (£827,416.57), 310 Recent Customers (£135,757.12), and 1,425 Others (£688,892.88).

## Recommendations
1. Protect the UK core while testing international expansion using repeat rates, acquisition cost and fulfilment economics.
2. Design retention experiments for Champions and Loyal customers; run controlled win-back tests for At Risk customers.
3. Improve CustomerID capture: 132,186 positive-sales lines lack an ID, limiting customer-level visibility.
4. Separate postage and manual/service charges from merchandise rankings.
5. Treat November's peak as a planning hypothesis, not proven seasonality: this dataset covers only about one year.

## Definitions and limitations
Gross sales = Quantity × UnitPrice on non-cancelled, positive-quantity, positive-price lines after exact duplicate removal. It excludes returns/cancellations and is not net revenue. It does not account for discounts, tax, shipping cost or margin. Customer RFM uses identified customers only, quintile scores, and a reference date one day after the latest observed invoice. The data represents one retailer over a short historical window; findings are descriptive, not causal.
