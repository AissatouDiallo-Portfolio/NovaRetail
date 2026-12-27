// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA3XRq04EARSD4XcZPWLOtN2b4wFI8ATHijW7CUjCu4PAlHMqm/yq3+vX8nL9uD3er8tl3/Z9q3V5ut+vf3Ndnh+3z+VS3+v/cB/DvYcYQ/SQY8geagzVw8MYHnp4HMNjD09jeOrheQzPLaxtPnzrZaDpNjXbVMOBcyNyw7kRueHciNxwbkRuODciN5wbkRvOjcgN50bkhnMjcsO5kblRgabb1GzTuencjNx0bkZuOjcjN52bkZvOzchN52bkpnMzctO5Gbnp3IzcdG5mblag6TY123RuObcit5xbkVvOrcgt51bklnMrcsu5Fbnl3Irccm5Fbjm3IrecW5lbFWi6Tc02v9xvP2dp4hC9BwAA"}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="NR_Dates",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Periode", Int64.Type}, {"Annee", Int64.Type}, {"Mois", Int64.Type}}, "fr-FR"),
    Cles = {"Periode"},
    Controle = if Table.RowCount(Resultat) <> 48 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 48 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Dates : cardinalité ou clé invalide pour cette édition" else Resultat,
    Ref = Table.SelectRows(Controle, each [Periode] = [Annee] * 100 + [Mois] and [Annee] >= 2022 and [Annee] <= 2025 and [Mois] >= 1 and [Mois] <= 12),
    Base = if Table.RowCount(Ref) <> 48 then error "Calendrier incomplet" else Ref,
    Liste = Table.AddColumn(Base, "Date", each let d = #date([Annee], [Mois], 1) in List.Dates(d, Date.DaysInMonth(d), #duration(1, 0, 0, 0))),
    Jours = Table.TransformColumnTypes(Table.ExpandListColumn(Liste, "Date"), {{"Date", type date}}),
    Trimestre = Table.AddColumn(Jours, "Trimestre", each "T" & Text.From(Date.QuarterOfYear([Date])), type text),
    Etiquette = Table.AddColumn(Trimestre, "MoisCourt", each Date.ToText([Date], "MMM", "fr-FR"), type text)
in
    Etiquette
