# Local data

The raw workbook is intentionally not committed to Git.

1. Download **Online Retail.xlsx** from the [UCI Online Retail dataset page](https://archive.ics.uci.edu/dataset/352/online+retail).
2. Save it in this folder as `Online Retail.xlsx`.
3. Run the project pipeline described in [the project README](../projects/retail-sales-performance/README.md).

UCI lists the dataset under **CC BY 4.0**. Retain attribution when using or redistributing the data. The source contains 541,909 transaction rows; the pipeline reports the actual cleaning counts when run.

Generated outputs are written under the project's `outputs/` folder and are ignored by Git. The primary sales extract excludes cancellation invoices and rows with non-positive quantity or unit price; it should not be described as net revenue after returns.
