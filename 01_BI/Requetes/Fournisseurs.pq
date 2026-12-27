// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVnLLLy3KyywuTi0tUrIy0FHyy89VslLyL0pKVarVQZM2hEmHAEUOr8zHVGEEU+F3eGVRfk4mpgpjmIqAnNTMPAXHzCKl2lgAKStjWIgAAAA="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="NR_Fournisseurs",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Fournisseur", Int64.Type}, {"Nom", type text}}, "fr-FR"),
    Cles = {"Fournisseur"},
    Controle = if Table.RowCount(Resultat) <> 4 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 4 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Fournisseurs : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
