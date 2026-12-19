# Findings & Business Recommendations

## Scope
The UCI Online Retail workbook contains 541,909 rows. After removing 5,268 exact duplicate rows, the primary positive-sales view contains 524,878 line items, 19,960 invoices, 4,338 identified customers, and 38 countries.

Gross sales means Quantity × UnitPrice on non-cancelled invoices with positive quantity and unit price. Returns/cancellations are exported separately; this is not net revenue. Customer RFM excludes rows without CustomerID.

## Validated findings
- Included positive-line gross sales: **£10,642,110.80**.
- Average invoice value: **£533.17**.
- The United Kingdom contributes **84.6%** of included gross sales (£9,001,744.09).
- November 2011 is the highest-sales observed month (£1,503,866.78; 2,769 invoices).
- Highest-revenue product code is DOTCOM POSTAGE (£206,248.77). This is a service/charge line, not merchandise; exclude postage and other charges before product merchandising decisions.
- 135,037 rows have missing CustomerID after exact deduplication.
- The observed period ends 2011-12-09, so December 2011 is incomplete.

## Recommendations
1. Treat November's peak as a planning hypothesis, not proven seasonality: the dataset covers only about one year.
2. Protect the UK core while testing international growth. Compare acquisition, fulfilment cost, and repeat rates by market before reallocating budget.
3. Separate merchandise from postage/fees in product rankings.
4. Use RFM segments for testable retention campaigns: prioritize recent, frequent, high-value customers and run controlled win-back tests for high-value lapsed customers.
5. Improve CustomerID capture. Customer-level retention metrics are not representative of unidentified transactions.

## Limitations
- One retailer and approximately one year of data; no causal conclusions.
- Positive-sales gross value excludes returns/cancellations and does not model discounts, taxes, shipping costs, or margin.
- Customer analysis excludes missing CustomerID.
- StockCode is more stable than free-text product descriptions.
