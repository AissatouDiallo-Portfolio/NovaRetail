// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVorKz0tVslLyyy9KUarVgfP9S1OLS5AFgktR5F1RZcNTk5RqYwFZ6vY8TwAAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="NR_Regions",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Zone", type text}}, "fr-FR"),
    Cles = {"Zone"},
    Controle = if Table.RowCount(Resultat) <> 5 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 5 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Regions : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
