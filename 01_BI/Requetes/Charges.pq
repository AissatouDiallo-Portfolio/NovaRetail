// Aissatou Diallo / NovaRetail
let
    Binaire = Binary.FromText(Text.Combine({"H4sIAAAAAAACA5XWu27VQBSF4XdxncLe90lvSkCiQAJRgHKKNERKSIV4d+iIfc54/JeW1l7SZ02xvv6ePl6eH58eLtO9zCLzcjd9efr572t6//T8MN1N756/P75M91k+z/Ofu37+w+vl5Rc5+PSK+lfW/vny4398mXW+mRfIFcoVxhXGFchVyFXKVcZVxlXINcg1yjXGNcY1yHXIdcp1xnXGdcgNyA3KDcYNxg3ITchNyk3GTcZNyC3ILcotxi3GLchtkNsotzFuY9zGuMvMuG/y57hvDs5w38RX1n6O21tV5R5+mN9xxwcb7ji+svYtdxHJW1yBXKFcYVxhXEFc7W7mklrSj/J77vBgyx3GV9a+e8wVN36Pdjdzr18oVxhXGFcgVyFXKVcZVxlXIdcg1yjXGNcY1yDXIdcp1xnXGdchNyA3KDcYNxg3IDchNyk3GTcZNyG3ILcotxi3GLcgt0Fuo9zGuI1xG+N2N3Onv7+ZxwdnuL3NPI6f4/ZWVZsll+Uov+OODzbccXxl7bsRWWZW13mBXKFcYVxhXEFc62/m1BQ/yu8f8/Bg+5iH8ZW177gWtsR1XiBXKFcYVxhXIFchVylXGVcZVyHXINco1xjXGNcg1yHXKdcZ1xnXITcgNyg3GDcYNyA3ITcpNxk3GTchtyC3KLcYtxi3ILdBbqPcxriNcRvj9jfz7f6DzTw8OMPtbuZh/By3u5ldNOaj/H5EDg+2I3IYX1n7livWvOl1XiBXKFcYVxhXENe7m7mFynW/9zfz+GDLHcZX1r7jhlbz67xArlCuMK4wrkCuQq5SrjKuMq5CrkGuUa4xrjGuQa5DrlOuM64zrkNuQG5QbjBuMG5AbkJuUm4ybjJuQm5BblFuMW4xbkFug9xGuY1xG+M2xu1u5k5/fzOPD85we5t5HD/H7a2qZbbWXI8Odt4TFxvwifwK+7dkzQy7QRZKFkwWSBZIlmPyt7/HgoSm2SwAAA=="}), BinaryEncoding.Base64),
    Copie = Table.FromRecords(Json.Document(Binary.Decompress(Binaire, Compression.GZip))),
    Donnees = if CheminExcel = null or Text.Trim(CheminExcel) = "" then Copie else Excel.Workbook(File.Contents(CheminExcel),null,true){[Item="NR_Charges",Kind="Table"]}[Data],
    Resultat = Table.TransformColumnTypes(Donnees, {{"Periode", Int64.Type}, {"Zone", type text}, {"Frais", Int64.Type}}, "fr-FR"),
    Cles = {"Periode","Zone"},
    Controle = if Table.RowCount(Resultat) <> 240 or Table.RowCount(Table.Distinct(Resultat, Cles)) <> 240 or List.Contains(List.Combine(Table.ToColumns(Table.SelectColumns(Resultat, Cles))),null) then error "Charges : cardinalité ou clé invalide pour cette édition" else Resultat,
    Valide = if Table.IsEmpty(Table.SelectRows(Controle, each [Periode] < 202201 or [Periode] > 202512)) then Controle else error "Valeur métier ou période hors limites",
    DateCle = Table.AddColumn(Valide, "DateMois", each #date(Number.IntegerDivide([Periode], 100), Number.Mod([Periode], 100), 1), type date)
in
    DateCle
