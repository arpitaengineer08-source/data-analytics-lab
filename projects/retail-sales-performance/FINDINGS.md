# Validated Findings & Business Recommendations

## Dataset and cleaning
The UCI Online Retail workbook contains 541,909 transaction lines (2010-12-01 to 2011-12-09). Exact deduplication removed 5,268 rows, leaving 536,641. The primary sales view retains 524,878 lines after excluding cancelled invoices, non-positive quantities/prices and invalid dates.

## Headline KPIs
- Positive-line gross sales: **£10,642,110.80** (not net revenue).
- Distinct invoices: **19,960**.
- Identified customers: **4,338**.
- Countries: **38**.
- Average order value: **£533.17**.
- 135,037 deduplicated rows have no CustomerID; customer analysis excludes these.

## Commercial findings
- United Kingdom sales are **£9,001,744.09**, approximately **84.6%** of positive-line gross sales.
- November 2011 is the strongest observed month: **£1,503,866.78** across 2,769 invoices.
- December 2011 is incomplete: the data ends on December 9.
- The top revenue code is DOTCOM POSTAGE (£206,248.77), a charge/service line, not a merchandise product. Exclude postage/manual/service codes from merchandise decisions.
- The RFM segmentation of 4,338 identified customers yields 942 Champions (about 21.7%) contributing £5,737,952.12; 661 At Risk customers contribute £823,912.44; 1,000 Loyal customers contribute £1,500,694.33.

## Recommendations
1. Protect the UK core while testing international expansion with market-level repeat rate, acquisition cost and fulfilment economics.
2. Design retention experiments for Champions and Loyal customers; run controlled win-back tests for At Risk customers.
3. Improve CustomerID capture because unidentified transactions are excluded from customer-level analysis.
4. Separate postage and manual/service charges from merchandise rankings.
5. Treat November peak as a planning hypothesis, not proven seasonality: this dataset spans only about one year.

## Definitions and limitations
Gross sales here = Quantity × UnitPrice on non-cancelled, positive-quantity, positive-price lines after exact duplicate removal. It excludes returns/cancellations and is not accounting net revenue or profit. It does not account for discounts, tax, shipping cost or margin. Customer RFM uses identified customers only, quintile scores, and a reference date one day after the latest observed invoice. One retailer and a short historical window do not support causal claims.
