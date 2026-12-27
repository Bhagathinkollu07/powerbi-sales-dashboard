// Power Query (M) for the Sales fact table.
// In Power BI: Get Data > Text/CSV > data/sales.csv, then Advanced Editor and paste this.
// Change FolderPath to where you saved the repo.
let
    FolderPath = "C:\projects\powerbi-sales-dashboard\data\",
    Source = Csv.Document(File.Contents(FolderPath & "sales.csv"), [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {
        {"SalesID", Int64.Type}, {"OrderDate", type date}, {"ProductID", Int64.Type},
        {"SalesRepID", Int64.Type}, {"RegionID", Int64.Type}, {"Quantity", Int64.Type},
        {"UnitPrice", Currency.Type}, {"SalesAmount", Currency.Type}, {"CostAmount", Currency.Type}}, "en-US"),
    // remove rows that can't be used, so refresh never breaks on bad data
    NoBlanks = Table.SelectRows(Typed, each [OrderDate] <> null and [SalesAmount] <> null),
    NoDuplicates = Table.Distinct(NoBlanks, {"SalesID"}),
    AddProfit = Table.AddColumn(NoDuplicates, "Profit", each [SalesAmount] - [CostAmount], Currency.Type)
in
    AddProfit
