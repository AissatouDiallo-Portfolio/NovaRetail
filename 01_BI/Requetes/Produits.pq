// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA53SO04DMRAG4KtYrrfIg/BIBxFBCAORgiiIKCbZkTKSH8HeKRDiPvgcvhgb0dhbxbSj8afR73/zJVfetUydnI8aqWiLWqOcSwXmgOJab0E2cgmG/saPQMHZ48ixtxQCsu9ffjeZM86dJXCHTFrce1ctTXLpFQKKZ9vWHzTNmRePdrcXKsXBPa7FITMumLOcWcNOPDkNlcYsN1astVBkapHzHLkF7rOlUBg32Mee4pCZFMxFzix8+jEoFFusly6LZFL0bMR6GM5J0lXx4ylqJ95SPOw/fWEpR4F8GFrTsodFoRcQPvjY6M79gyo6fdcvtigeHJwmvf8C7DbLrWYDAAA="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="NR_Produits",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Produit", Int64.Type}, {"Libelle", type text}, {"Famille", type text}, {"Fournisseur", Int64.Type}}, "fr-FR"),
    Cles = {"Produit"},
    Controle = if Table.RowCount(Resultat) <> 12 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 12 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Produits : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
