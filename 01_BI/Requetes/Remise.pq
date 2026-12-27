// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVgpLzEktLVKy0jWt1UHimaDwjFF4Rig8Q2SeATIHRQZFE4p5KFaZ1sYCAE58e0GVAAAA"}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Valeur", Int64.Type}}, "fr-FR"),
    Cles = {"Valeur"},
    Controle = if Table.RowCount(Resultat) <> 11 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 11 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Remise : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
