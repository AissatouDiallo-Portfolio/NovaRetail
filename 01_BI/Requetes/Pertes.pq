// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVgpLzEktLVKy0jU1qNVB4pqYonJRZY1RZY1RZY1QZY1QZQ1RZQ1RZVEkUaRQZFB1oRqJah+qY1BdiuoNVD+iBgAwdGIB9/1zgi4BAAA="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Valeur", Int64.Type}}, "fr-FR"),
    Cles = {"Valeur"},
    Controle = if Table.RowCount(Resultat) <> 21 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 21 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Pertes : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
