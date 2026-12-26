# Power Query transformations

[Project overview](../README.md) · [Data model](model.md)

The three queries import named Excel tables. This reference uses a text parameter called **WorkbookPath** in place of the original Windows file path. To reuse these examples in a new report, create that parameter with the full path to the downloaded workbook. Paste each block into a separate blank query and give it the indicated name. The original PBIX already contains the queries and only needs a source change if you want to refresh.

## CustomerData

```powerquery
let
    Source = Excel.Workbook(File.Contents(WorkbookPath), null, true),
    CustomerData_Table = Source{[Item="CustomerData",Kind="Table"]}[Data],
    #"Changed Type" = Table.TransformColumnTypes(CustomerData_Table,
        {{"CustomerID", type text},
         {"CustomerName", type text},
         {"Segment", type text},
         {"Region", type text},
         {"State", type text},
         {"City", type text}})
in
    #"Changed Type"
```

## ProductData

```powerquery
let
    Source = Excel.Workbook(File.Contents(WorkbookPath), null, true),
    ProductData_Table = Source{[Item="ProductData",Kind="Table"]}[Data],
    #"Changed Type" = Table.TransformColumnTypes(ProductData_Table,
        {{"ProductID", type text},
         {"ProductName", type text},
         {"Category", type text},
         {"Subcategory", type text}})
in
    #"Changed Type"
```

## SalesData

```powerquery
let
    Source = Excel.Workbook(File.Contents(WorkbookPath), null, true),
    SalesData_Table = Source{[Item="SalesData",Kind="Table"]}[Data],
    #"Changed Type" = Table.TransformColumnTypes(SalesData_Table,
        {{"LineID", type text},
         {"OrderID", type text},
         {"OrderDate", type date},
         {"CustomerID", type text},
         {"ProductID", type text},
         {"Quantity", Int64.Type},
         {"UnitPrice", Currency.Type},
         {"Discount", Percentage.Type},
         {"UnitCost", Currency.Type},
         {"Sales", Currency.Type},
         {"Profit", Currency.Type},
         {"Channel", type text}}),
    #"Added Custom" = Table.AddColumn(#"Changed Type", "DiscountBand", each if [Discount] = 0 then "No discount"
        else if [Discount] < 0.20 then "Under 20%"
        else "20% or more"),
    #"Changed Type1" = Table.TransformColumnTypes(#"Added Custom",
        {{"DiscountBand", type text}})
in
    #"Changed Type1"
```
