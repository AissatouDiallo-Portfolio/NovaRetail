// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA4uuVgrILy5JVbJScnZUyEstUdJR8i9KKQIKGNTqICQdkzMSS4oRkobIkr6JRempCklFpUAeXIURsoqA1KKS1GKFlFSF4pL85GyEKmNkVW5FiZnFCmmZFalINpkgq3B18gxxcURImtbGAgAWwy3KwgAAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Poste", type text}, {"Ordre", Int64.Type}}, "fr-FR"),
    Cles = {"Poste"},
    Controle = if Table.RowCount(Resultat) <> 6 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 6 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Postes : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
