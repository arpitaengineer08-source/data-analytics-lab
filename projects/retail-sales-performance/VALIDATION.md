# Full Dataset Validation

## Dataset
Original user-provided UCI Online Retail workbook, extracted from `online+retail.zip`. It contains 541,909 rows and eight transaction columns.

## Reproduced results
- Raw rows: 541,909
- Exact duplicates removed: 5,268
- Rows after deduplication: 536,641
- Excluded after deduplication: 11,763
- Positive-sales rows retained: 524,878
- Positive-line gross sales: £10,642,110.804
- Distinct invoices: 19,960
- Identified customers: 4,338
- Countries: 38
- Positive-sales rows without CustomerID: 132,186

The full workbook was loaded and processed with the repository pipeline logic. Both unit tests passed in the available Python runtime. Summary CSVs and chart outputs were regenerated from the original workbook.

A separate isolated virtual environment was created, but dependency installation from PyPI was blocked by network restrictions in the execution environment. The local run is therefore not described as a fully clean dependency installation. The GitHub Actions workflow is configured to download the public workbook on a fresh GitHub-hosted runner, install dependencies, run tests, execute the complete pipeline and assert headline metrics. The green CI run will provide clean-runner verification.

## Metric definitions
Gross sales are positive invoice-line Quantity × UnitPrice after exact duplicate removal and exclusion of cancelled, non-positive and invalid rows. This is not net revenue or profit. Customer metrics exclude missing CustomerID rows. December 2011 is incomplete (source ends 9 December).
