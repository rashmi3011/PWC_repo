[StagingDefinition = [Kind = "FastCopy"]]
section Section1;
[DataDestinations = {[Definition = [Kind = "Reference", QueryName = "sales csv_DataDestination", IsNewTarget = true], Settings = [Kind = "Automatic", TypeSettings = [Kind = "Table"]]]}]
shared #"sales csv" = let
  Source = Lakehouse.Contents(null),
  Navigation = Source{[workspaceId = "c82cd519-c5e9-446a-acc5-b79496e78f30"]}[Data],
  #"Navigation 1" = Navigation{[lakehouseId = "5d5f9934-b6dd-46df-b228-51da360782da"]}[Data],
  #"Navigation 2" = #"Navigation 1"{[Id = "Files", ItemKind = "Folder"]}[Data],
  #"Navigation 3" = #"Navigation 2"{[Name = "new_data"]}[Content],
  #"Navigation 4" = #"Navigation 3"{[Name = "sales.csv"]}[Content],
  #"Imported CSV" = Csv.Document(#"Navigation 4", [Delimiter = ",", Columns = 9, Encoding = 65001, QuoteStyle = QuoteStyle.None]),
  #"Removed columns" = Table.RemoveColumns(#"Imported CSV", {"Column7"}),
  #"Promoted headers" = Table.PromoteHeaders(#"Removed columns", [PromoteAllScalars = true]),
  #"Changed column type" = Table.TransformColumnTypes(#"Promoted headers", {{"SalesOrderNumber", type text}, {"SalesOrderLineNumber", Int64.Type}, {"OrderDate", type date}, {"CustomerName", type text}, {"EmailAddress", type text}, {"Item", type text}, {"UnitPrice", type number}, {"TaxAmount", type number}}),
  #"Kept top rows" = Table.FirstN(#"Changed column type", 60),
  #"Removed columns 1" = Table.RemoveColumns(#"Kept top rows", {"SalesOrderLineNumber"}),
  #"Split column by delimiter" = Table.SplitColumn(#"Removed columns 1", "CustomerName", Splitter.SplitTextByDelimiter(" "), {"CustomerName.1", "CustomerName.2"}),
  #"Renamed columns" = Table.RenameColumns(#"Split column by delimiter", {{"CustomerName.1", "FirstName"}, {"CustomerName.2", "LastName"}})
in
  #"Renamed columns";
shared #"sales csv_DataDestination" = let
  Pattern = Lakehouse.Contents([CreateNavigationProperties = false, EnableFolding = false, HierarchicalNavigation = true, EnableVorder = true, OutputMetadataRefresh = true]),
  Navigation_1 = Pattern{[workspaceId = "."]}[Data],
  Navigation_2 = Navigation_1{[lakehouseName = "LAKEHOUSE_DAY2"]}[Data],
  Navigation_3 = Navigation_2{[Id = "dbo", ItemKind = "Schema"]}[Data],
  TableNavigation = Navigation_3{[Id = "sales_dataflow", ItemKind = "Table"]}?[Data]?
in
  TableNavigation;
