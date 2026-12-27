// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA13RKw6AQAxF0b2MhoThDwvBTBAIHIoERdg7yDnIm6bt7Wu6w7Id+3WGuYzdU+TYio1Yi1GswAkaoQHqIYX0UednkxMqVGhiHquwQBB3zuJi0zAqczRkP/C9Z30BdQw3hq8BAAA="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = Copie,
    Resultat = Table.TransformColumnTypes(Donnees, {{"Valeur", Int64.Type}}, "fr-FR"),
    Cles = {"Valeur"},
    Controle = if Table.RowCount(Resultat) <> 31 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 31 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Unitaire : cardinalité ou clé invalide pour cette édition" else Resultat
in
    Controle
