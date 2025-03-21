-- SQL script to create the database for project part 1 in TDT4145.
-- Created by:
-- Group 130

--PRAGMA foreign_keys = ON;

-- Drop existing tables if there are any
DROP TABLE IF EXISTS Flyselskap;
DROP TABLE IF EXISTS Flytype;
DROP TABLE IF EXISTS Flyprodusent;
DROP TABLE IF EXISTS FlytyperIFlyselskap;
DROP TABLE IF EXISTS Flyplass;
DROP TABLE IF EXISTS Fly;
DROP TABLE IF EXISTS Rad;
DROP TABLE IF EXISTS Flyrute;
DROP TABLE IF EXISTS Sete;
DROP TABLE IF EXISTS Delflyvning;
DROP TABLE IF EXISTS Flyvning;
DROP TABLE IF EXISTS Kunde;
DROP TABLE IF EXISTS Billettkjop;
DROP TABLE IF EXISTS FlyBillett;
DROP TABLE IF EXISTS Bagasje;
DROP TABLE IF EXISTS FlyvningMellom;
DROP TABLE IF EXISTS FlyBygdAv;
DROP TABLE IF EXISTS DelFlyvningBillett;
DROP TABLE IF EXISTS InnsjekketBagasje;
DROP TABLE IF EXISTS HarBagasje;
DROP TABLE IF EXISTS HarRute;
DROP TABLE IF EXISTS Fordelsprogram;

-- Flyselskap tabell
CREATE TABLE Flyselskap(
    Flyselskapskode CHAR(2) PRIMARY KEY, 
    Navn VARCHAR(15) NOT NULL
);

-- Flyprodusent tabell
CREATE TABLE Flyprodusent (
	Navn VARCHAR(100) PRIMARY KEY, 
	Stiftelsesaar INT NOT NULL, 
	Nasjonalitet VARCHAR(50) NOT NULL
);

-- Flytype tabell
CREATE TABLE Flytype(
	Navn VARCHAR(50) PRIMARY KEY,
	Antallseter INT,
	ForsteProdaar YEAR NOT NULL,
	SisteProdaar YEAR, 
	Produsent VARCHAR(100) NOT NULL,
	FOREIGN KEY (Produsent) REFERENCES Flyprodusent (Navn)
);

-- FlytyperIFlyselskap tabell
CREATE TABLE FlytyperIFlyselskap (
	flyselskapskode CHAR(2) NOT NULL, 
	Flytypenavn VARCHAR(50) NOT NULL,
	FOREIGN KEY (flyselskapskode) REFERENCES Flyselskap (flyselskapskode),
	FOREIGN KEY (Flytypenavn) REFERENCES Flytype (Navn)
);

-- Flyplass tabell
CREATE TABLE Flyplass (
	Flyplasskode CHAR(3) PRIMARY KEY,
	Flyplassnavn VARCHAR(100) NOT NULL
);

-- Fly tabell
CREATE TABLE Fly (
	RegNr CHAR(6) PRIMARY KEY,
	Navn VARCHAR(50),
	AarSattIDrift YEAR NOT NULL,
	Flytypenavn VARCHAR (50) NOT NULL,
	flyselskapskode char(2) NOT NULL,
	FOREIGN KEY (flyselskapskode) REFERENCES Flyselskap (flyselskapskode),
	FOREIGN KEY (Flytypenavn) REFERENCES Flytype (Navn)
);

-- Flyrute
CREATE TABLE Flyrute (
	Flyrutenr VARCHAR(10) PRIMARY KEY,
	Ukedagskode INT NOT NULL,
	Oppstartsdato DATE,
	Sluttdato DATE,
	flyselskapskode CHAR(2) NOT NULL,
	FlytypePaaRute VARCHAR(50) NOT NULL,
	FOREIGN KEY (flyselskapskode) REFERENCES Flyselskap (flyselskapskode),
	FOREIGN KEY (FlytypePaaRute) REFERENCES Flytype (Navn)
);

-- Rad
CREATE TABLE Rad(
	RadID INT PRIMARY KEY,
    RadVedNodutgang BOOLEAN NOT NULL DEFAULT FALSE,
	RadNr INT NOT NULL,
	Flytypenavn VARCHAR(50) NOT NULL,
	FOREIGN KEY (Flytypenavn) REFERENCES Flytype (Navn)
);

-- Sete (svak klasse)
CREATE TABLE Sete(
	SeteNr CHAR(1) NOT NULL,
	RadID INT NOT NULL,
    PRIMARY KEY (SeteNr, RadID),
	FOREIGN KEY (RadID) REFERENCES Rad (RadID)
);

-- Flyvning tabell
CREATE TABLE Flyvning (
	Lopenummer INT UNIQUE, 
	FlyvningStatus VARCHAR(20) NOT NULL,
    Dato DATE NOT NULL, 
	FlyRegNr CHAR(6) NOT NULL,
    FlyruteNr VARCHAR(10) NOT NULL,
    PRIMARY KEY (Lopenummer, FlyruteNr),
	FOREIGN KEY(FlyRegNr) REFERENCES Fly(RegNr),
    FOREIGN KEY(FlyruteNr) REFERENCES Flyrute(Flyrutenr)
);

-- Delflyvning tabell
CREATE TABLE Delflyvning (
	DelflyvningID INT PRIMARY KEY, 
	Startflyplass CHAR(3) NOT NULL, 
	Sluttflyplass CHAR(3) NOT NULL, 
	Avgangstid TIME NOT NULL, 
	Ankomsttid TIME NOT NULL,
	Premiumpris INT NOT NULL,
	Okonomipris INT NOT NULL,
	Budsjettpris INT NOT NULL, 
	FlyvningLopNr INT NOT NULL,
	FOREIGN KEY(FlyvningLopNr) REFERENCES Flyvning(Lopenummer)
);


-- Kunde tabell
CREATE TABLE Kunde (
	Kundenr INT PRIMARY KEY, 
	Fornavn VARCHAR(100) NOT NULL, 
	Etternavn VARCHAR(100) NOT NULL,
	Telefonnr VARCHAR(20) NOT NULL,
	Epost VARCHAR(50) NOT NULL,
	Nasjonalitet VARCHAR(50) NOT NULL
);

-- Billettkjøp tabell
CREATE TABLE Billettkjop(
	KjopRefNr INT PRIMARY KEY, 
	TurRetur BOOLEAN NOT NULL DEFAULT FALSE, 
	Totalpris INT NOT NULL,
	Kundenr INT NOT NULL,
	FOREIGN KEY(Kundenr) REFERENCES Kunde(Kundenr)
);

-- Flybillett tabell
CREATE TABLE Flybillett (
	BillettID INT PRIMARY KEY, 
	BetaltPris INT NOT NULL,
	Setevalg VARCHAR(3) NOT NULL,
    Kategori VARCHAR(20) NOT NULL,
	Refnummer VARCHAR(100) NOT NULL,
	FOREIGN KEY(Refnummer) REFERENCES Billettkjop(KjopRefNr)
);

-- Bagasje tabell
CREATE TABLE Bagasje (
	Regnr INT PRIMARY KEY, 
	Vekt INT NOT NULL,
	Innleveringstid time NOT NULL
);
	
-- FlyvningMellom tabell
CREATE TABLE FlyvningMellom (
	FlyplasskodeFra CHAR(3) NOT NULL,
    FlyplasskodeTil CHAR(3) NOT NULL,
	FlyvningLopNr INT,
	FaktiskAvgang time NOT NULL,
	FaktiskAnkomst time NOT NULL,
	FOREIGN KEY(FlyvningLopNr) REFERENCES Flyvning(Lopenummer),
	FOREIGN KEY(FlyplasskodeFra) REFERENCES Flyplass(Flyplasskode),
    FOREIGN KEY(FlyplasskodeTil) REFERENCES Flyplass(Flyplasskode)
);

-- FlyBygdAv tabell
CREATE TABLE FlyBygdAv (
	RegNr CHAR(6) NOT NULL,
	Serienummer VARCHAR(30) NOT NULL,
	Produsentnavn VARCHAR(100) NOT NULL,
	FOREIGN KEY(Regnr) REFERENCES Fly(RegNr),
	FOREIGN KEY(Produsentnavn) REFERENCES Flyprodusent(Navn)
);


-- FlyvningBillett tabell
CREATE TABLE DelFlyvningBillett (
	BillettID INT,
	DelflyvID INT NOT NULL,
	FOREIGN KEY(BillettID) REFERENCES Flybillett(BillettID),
	FOREIGN KEY(DelflyvID) REFERENCES Delflyvning(DelflyvningID)
);

-- InnsjekketBagasje tabell
CREATE TABLE InnsjekketBagasje (
	BagasjeRegNr INT,
	DelflyvID INT NOT NULL,
	FOREIGN KEY(BagasjeRegNr) REFERENCES Bagasje(Regnr),
	FOREIGN KEY(DelflyvID) REFERENCES Delflyvning(DelflyvningID)
);

-- HarBagasje tabell
CREATE TABLE HarBagasje (
	BagasjeRegNr INT,
	BillettID INT NOT NULL,
	FOREIGN KEY(BagasjeRegNr) REFERENCES Bagasje(Regnr),
	FOREIGN KEY(BillettID) REFERENCES Flybillett(BillettID)
);

-- HarRute tabell
CREATE TABLE HarRute (
	Flyplasskode VARCHAR(3)NOT NULL,
	FlyRutenr VARCHAR(10) NOT NULL,
	FOREIGN KEY(Flyplasskode) REFERENCES Flyplass(Flyplasskode),
	FOREIGN KEY(FlyRutenr) REFERENCES Flyrute(Flyrutenr)
);

-- Fordelsprogram Tabell
CREATE TABLE Fordelsprogram (
	Kundenr INT NOT NULL,
	Referanse VARCHAR(500),
	flyselskapskode VARCHAR(255) NOT NULL,
	FOREIGN KEY(Kundenr) REFERENCES Kunde(Kundenr),
	FOREIGN KEY(flyselskapskode) REFERENCES Flyselskap(flyselskapskode)
);