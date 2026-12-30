let
    // Put all source CSV files in the same folder. The query combines every CSV in that folder.
    FolderPath = "C:\\PATH\\TO\\YOUR\\CSV\\FOLDER",
    Source = Folder.Files(FolderPath),
    CSVFiles = Table.SelectRows(Source, each Text.Lower([Extension]) = ".csv"),
    Imported = Table.AddColumn(CSVFiles, "Data", each Csv.Document([Content],[Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv])),
    Promoted = Table.AddColumn(Imported, "Promoted", each Table.PromoteHeaders([Data],[PromoteAllScalars=true])),
    Combined = Table.Combine(Promoted[Promoted]),
    Typed = Table.TransformColumnTypes(Combined,{
        {"ticker", type text}, {"exchange", type text}, {"date", type date},
        {"open", type number}, {"high", type number}, {"low", type number},
        {"close", type number}, {"volume", Int64.Type}
    }),
    AddQuarter = Table.AddColumn(Typed, "Quarter", each Date.ToText([date],"yyyy") & "Q" & Number.ToText(Date.QuarterOfYear([date])), type text),
    AddTradingTurnover = Table.AddColumn(AddQuarter, "Trading Turnover", each [close] * [volume], type number),
    AddPriceChange = Table.AddColumn(AddTradingTurnover, "Price Change %", each if [open] = 0 then null else ([close]-[open])/[open]*100, type number)
in
    AddPriceChange