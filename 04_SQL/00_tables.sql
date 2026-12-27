-- Aissatou Diallo / NovaRetail
PRAGMA foreign_keys=ON;
CREATE TABLE Regions (
  Zone TEXT NOT NULL,
  PRIMARY KEY(Zone)
);
CREATE TABLE Fournisseurs (
  Fournisseur INTEGER NOT NULL,
  Nom TEXT NOT NULL,
  PRIMARY KEY(Fournisseur)
);
CREATE TABLE Produits (
  Produit INTEGER NOT NULL,
  Libelle TEXT NOT NULL,
  Famille TEXT NOT NULL,
  Fournisseur INTEGER NOT NULL REFERENCES Fournisseurs(Fournisseur),
  PRIMARY KEY(Produit)
);
CREATE TABLE Clients (
  Client INTEGER NOT NULL,
  Segment TEXT NOT NULL,
  PRIMARY KEY(Client)
);
CREATE TABLE Sites (
  Site INTEGER NOT NULL,
  Zone TEXT NOT NULL REFERENCES Regions(Zone),
  Canal TEXT NOT NULL,
  Enseigne TEXT NOT NULL,
  PRIMARY KEY(Site)
);
CREATE TABLE Dates (
  Periode INTEGER NOT NULL,
  Annee INTEGER NOT NULL,
  Mois INTEGER NOT NULL,
  PRIMARY KEY(Periode)
);
CREATE TABLE Ventes (
  Ticket INTEGER NOT NULL,
  Periode INTEGER NOT NULL REFERENCES Dates(Periode),
  Site INTEGER NOT NULL REFERENCES Sites(Site),
  Produit INTEGER NOT NULL REFERENCES Produits(Produit),
  Client INTEGER NOT NULL REFERENCES Clients(Client),
  Qte INTEGER NOT NULL,
  Poids INTEGER NOT NULL,
  Prix INTEGER NOT NULL,
  Rabais INTEGER NOT NULL,
  Cout INTEGER NOT NULL,
  PRIMARY KEY(Ticket)
);
CREATE TABLE Charges (
  Periode INTEGER NOT NULL REFERENCES Dates(Periode),
  Zone TEXT NOT NULL REFERENCES Regions(Zone),
  Frais INTEGER NOT NULL,
  PRIMARY KEY(Periode,Zone)
);
CREATE TABLE Stocks (
  Periode INTEGER NOT NULL REFERENCES Dates(Periode),
  Zone TEXT NOT NULL REFERENCES Regions(Zone),
  Produit INTEGER NOT NULL REFERENCES Produits(Produit),
  Valeur INTEGER NOT NULL,
  Dormant INTEGER NOT NULL,
  Rupture INTEGER NOT NULL,
  Perte INTEGER NOT NULL,
  PRIMARY KEY(Periode,Zone,Produit)
);
CREATE TABLE Budget (
  Periode INTEGER NOT NULL REFERENCES Dates(Periode),
  Zone TEXT NOT NULL REFERENCES Regions(Zone),
  Cible INTEGER NOT NULL,
  Objectif INTEGER NOT NULL,
  PRIMARY KEY(Periode,Zone)
);
CREATE TABLE Previsions (
  Periode INTEGER NOT NULL REFERENCES Dates(Periode),
  Zone TEXT NOT NULL REFERENCES Regions(Zone),
  RF INTEGER NOT NULL,
  Projection INTEGER NOT NULL,
  ErreurRF REAL NOT NULL,
  ErreurNaive REAL NOT NULL,
  PRIMARY KEY(Periode,Zone)
);