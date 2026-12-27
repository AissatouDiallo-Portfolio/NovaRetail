Attribute VB_Name = "NovaRetail"
' Aissatou Diallo / NovaRetail
Option Explicit

' Importer dans une copie .xlsm du classeur financier.
Public Sub ActualiserNovaRetail()
    On Error GoTo Echec
    Dim ancien As Boolean
    ancien = Application.ScreenUpdating
    Application.ScreenUpdating = False
    If ThisWorkbook.Connections.Count > 0 Then
        ThisWorkbook.RefreshAll
        Application.CalculateUntilAsyncQueriesDone
    End If
    Application.CalculateFull
    Application.ScreenUpdating = ancien
    MsgBox "Calcul termine. Connexions du classeur : " & ThisWorkbook.Connections.Count, vbInformation
    Exit Sub
Echec:
    Application.ScreenUpdating = ancien
    MsgBox Err.Description, vbExclamation
End Sub

Public Sub ExporterSynthese()
    On Error GoTo Echec
    Dim cible As Variant, feuille As Worksheet
    Set feuille = ThisWorkbook.Worksheets("Synthese")
    cible = Application.GetSaveAsFilename(InitialFileName:="NovaRetail_Synthese_" & Format(Now, "yyyymmdd_hhnnss") & ".pdf", FileFilter:="PDF (*.pdf), *.pdf")
    If VarType(cible) = vbBoolean Then Exit Sub
    If Len(Dir(CStr(cible))) > 0 Then
        If MsgBox("Remplacer le PDF existant ?", vbYesNo + vbQuestion) <> vbYes Then Exit Sub
    End If
    feuille.Calculate
    With feuille.PageSetup
        .PrintArea = "$B$2:$F$24"
        .Orientation = xlLandscape
        .Zoom = False
        .FitToPagesWide = 1
        .FitToPagesTall = 1
        .CenterHorizontally = True
    End With
    feuille.ExportAsFixedFormat Type:=xlTypePDF, Filename:=CStr(cible), Quality:=xlQualityStandard, OpenAfterPublish:=True
    Exit Sub
Echec:
    MsgBox Err.Description, vbExclamation
End Sub
