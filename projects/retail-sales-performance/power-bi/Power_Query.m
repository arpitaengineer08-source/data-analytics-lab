// Power BI > Get Data > Blank Query > Advanced Editor
// Run the Python pipeline first. Set CsvPath to the absolute path of outputs/cleaned_sales.csv.
let
    CsvPath = "C:\\YOUR\\PATH\\data-analytics-lab\\projects\\retail-sales-performance\\outputs\\cleaned_sales.csv",
    Source = Csv.Document(File.Contents(CsvPath), [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Promoted, {
        {"InvoiceNo", type text}, {"StockCode", type text}, {"Description", type text},
        {"Quantity", Int64.Type}, {"InvoiceDate", type datetime}, {"UnitPrice", Currency.Type},
        {"CustomerID", Int64.Type}, {"Country", type text}, {"Revenue", Currency.Type},
        {"InvoiceMonth", type text}
    }, "en-GB"),
    CleanText = Table.TransformColumns(Types, {
        {"InvoiceNo", each Text.Trim(_), type text},
        {"StockCode", each Text.Trim(_), type text},
        {"Country", each Text.Trim(_), type text}
    })
in
    CleanText
