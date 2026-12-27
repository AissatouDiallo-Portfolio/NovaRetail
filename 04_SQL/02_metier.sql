-- Aissatou Diallo / NovaRetail
-- 1. Comparatif annuel et marge pondérée
SELECT Periode/100 AS Annee,SUM(CA) AS VentesHT,SUM(EBITDA) AS Excedent,
 ROUND(100.0*SUM(EBITDA)/NULLIF(SUM(CA),0),2) AS TauxPct,SUM(EBITDA-Objectif) AS EcartBudget
FROM Mensuel GROUP BY Annee ORDER BY Annee;
-- 2. Même mois N-1 et cumul annuel par territoire
WITH serie AS (SELECT *,LAG(CA,12) OVER(PARTITION BY Zone ORDER BY Periode) AS N1,
 SUM(CA) OVER(PARTITION BY Zone,Periode/100 ORDER BY Periode ROWS UNBOUNDED PRECEDING) AS Cumul
 FROM Mensuel)
SELECT Zone,Periode,Cumul,ROUND(100*(CA/NULLIF(N1,0)-1),2) AS VariationPct FROM serie WHERE Periode>=202501;
-- 3. Pareto du CA par référence. Inclure la ligne qui franchit le seuil.
WITH produits_ca AS (SELECT Libelle,SUM(CA) V FROM Flux WHERE Annee=2025 GROUP BY Libelle),
part AS (SELECT *, SUM(V) OVER (ORDER BY V DESC,Libelle ROWS UNBOUNDED PRECEDING) total, SUM(V) OVER() n FROM produits_ca)
SELECT Libelle,V,ROUND(100*total/n,2) CumulPct, CASE WHEN total-V<0.8*n THEN 'A' WHEN total-V<0.95*n THEN 'B' ELSE 'C' END Classe FROM part ORDER BY total;
-- 4. Trois premières boutiques par zone, site web exclu
WITH magasins AS (SELECT Zone,Site,SUM(CA-Achats) Marge FROM Flux WHERE Annee=2025 AND Canal='Boutique' GROUP BY Zone,Site),
top AS (SELECT *,ROW_NUMBER() OVER(PARTITION BY Zone ORDER BY Marge DESC,Site) rang FROM magasins)
SELECT * FROM top WHERE rang<=3 ORDER BY Zone,rang;
-- 5. Rétention par segment du panel, acheteurs uniques
WITH actifs AS (SELECT DISTINCT Annee,Client,Segment FROM Flux)
SELECT a.Segment, COUNT(*) Base,COUNT(b.Client) Revenus,ROUND(100.0*COUNT(b.Client)/COUNT(*),1) TauxPct
FROM actifs a LEFT JOIN actifs b ON a.Client=b.Client AND b.Annee=a.Annee+1
WHERE a.Annee=2024 GROUP BY a.Segment;
-- 6. Ruptures et capital dormant à la clôture
SELECT p.Libelle,SUM(s.Rupture) MoisZoneEnRupture,SUM(CASE WHEN s.Periode=202512 THEN s.Dormant ELSE 0 END) DormantDec
FROM Stocks s JOIN Produits p USING(Produit) WHERE s.Periode>=202501 GROUP BY p.Libelle ORDER BY DormantDec DESC;
-- 7. Marge des commandes les plus remisées, par fournisseur
SELECT f.Nom,SUM(CA) Ventes, ROUND(100*SUM(CA-Achats)/NULLIF(SUM(CA),0),2) TauxPct
FROM Flux JOIN Fournisseurs f USING(Fournisseur) WHERE Annee=2025 AND Rabais>=Prix*0.15 GROUP BY f.Nom;
-- 8. Contrôle du nombre de transactions et des clés étrangères
SELECT (SELECT COUNT(*) FROM Ventes)-(SELECT COUNT(*) FROM Flux) AS EcartLignes;
PRAGMA foreign_key_check;
