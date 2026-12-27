-- Aissatou Diallo / NovaRetail
-- Rejouer ce SELECT dans SQLite. Les montants sont en euros.
WITH resultat(Indicateur,Observe,Attendu) AS (
    SELECT 'CA 2025', sum(CA), 272094404 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'EBITDA 2025', sum(EBITDA), 33339795 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'Écart EBITDA', sum(EBITDA-Objectif), -5075858 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'CA Nord', sum(case when Zone='Nord' then CA else 0 end), 62159638 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'EBITDA Web', sum(case when Zone='Web' then EBITDA else 0 end), 623565 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'Gain scénario', round(sum((CA+0.01*Brut-Achats)*0.98-Pertes*0.90-Frais-EBITDA),2), 1399386.04 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'Sans choc', sum(CA-Achats-Pertes-Frais-EBITDA), 0 FROM Mensuel WHERE Periode / 100 = 2025
    UNION ALL
    SELECT 'Projection 2026', (select sum(Projection) from Previsions), 279370771
)
SELECT *, ABS(Observe - Attendu) < 0.005 AS Conforme FROM resultat;
