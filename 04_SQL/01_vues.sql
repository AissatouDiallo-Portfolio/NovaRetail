-- Aissatou Diallo / NovaRetail
-- SQLite. Les montants de la table Ventes sont au prix d'une unité en centimes.
DROP VIEW IF EXISTS Flux;
CREATE VIEW Flux AS
SELECT v.*, d.Annee,d.Mois,m.Zone,m.Canal,p.Famille,p.Libelle,p.Fournisseur,c.Segment,
 v.Qte*v.Poids AS Unites, v.Qte*v.Poids*v.Prix/100.0 AS Brut,
 v.Qte*v.Poids*v.Rabais/100.0 AS Remises,
 v.Qte*v.Poids*(v.Prix-v.Rabais)/100.0 AS CA,
 v.Qte*v.Poids*v.Cout/100.0 AS Achats
FROM Ventes v JOIN Dates d USING(Periode) JOIN Sites m USING(Site)
JOIN Produits p USING(Produit) JOIN Clients c USING(Client);
-- Trois grains différents. Agréger avant la jointure pour éviter de multiplier les coûts.
DROP VIEW IF EXISTS Mensuel;
CREATE VIEW Mensuel AS
WITH ventes_m AS (
 SELECT Periode,Zone,SUM(Unites) Unites,SUM(Brut) Brut,SUM(Remises) Remises,SUM(CA) CA,SUM(Achats) Achats
 FROM Flux GROUP BY Periode,Zone
), pertes_m AS (
 SELECT Periode,Zone,SUM(Perte) Pertes,SUM(Valeur) Stock FROM Stocks GROUP BY Periode,Zone
)
SELECT v.*,p.Pertes,p.Stock,h.Frais,b.Cible,b.Objectif, v.CA-v.Achats AS Marge,
 v.CA-v.Achats-p.Pertes-h.Frais AS EBITDA
FROM ventes_m v JOIN pertes_m p USING(Periode,Zone)
JOIN Charges h USING(Periode,Zone) JOIN Budget b USING(Periode,Zone);

