// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVnJNS0stUbJSCsvPKc1NVdJR8i9KKUpVsjKo1UFI+mZWIGQMkWVCEosy0xByRshyQam5mcWpxQhZY2RZ5/zDu0sUSvMySxIzi5AsNkFWFJBaVIJsgimypFtRYiaSnFltLACIIpYY0AAAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Effet", type text}, {"Ordre", Int64.Type}}, "fr-FR"),
    Cles = {"Effet"},
    Controle = if Table.RowCount(Resultat) <> 7 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 7 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Effets : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
