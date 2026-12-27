// Products (repeat the same pattern for regions.csv, sales_reps.csv and targets.csv,
// each as its own query with its own types).
let
    FolderPath = "C:\projects\powerbi-sales-dashboard\data\",
    Source = Csv.Document(File.Contents(FolderPath & "products.csv"), [Delimiter = ",", Encoding = 65001]),
    Promoted = Table.PromoteHeaders(Source, [PromoteAllScalars = true]),
    Typed = Table.TransformColumnTypes(Promoted, {
        {"ProductID", Int64.Type}, {"Product", type text}, {"Category", type text},
        {"UnitCost", Currency.Type}, {"UnitPrice", Currency.Type}}, "en-US"),
    Trimmed = Table.TransformColumns(Typed, {{"Product", Text.Trim}, {"Category", Text.Trim}})
in
    Trimmed

// Targets query: MonthStart as date, TargetAmount as currency
// let
//     Source = Csv.Document(File.Contents(FolderPath & "targets.csv"), [Delimiter = ","]),
//     Promoted = Table.PromoteHeaders(Source),
//     Typed = Table.TransformColumnTypes(Promoted, {{"RegionID", Int64.Type}, {"MonthStart", type date}, {"TargetAmount", Currency.Type}}, "en-US")
// in Typed
