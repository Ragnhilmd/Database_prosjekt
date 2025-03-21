# Filstruktur og hvordan kjøre koden

Velkommen til flydatabasen vår. Dette er en manual for hvordan man skal gå frem for å kjøre koden, i tillegg til en oversikt over filene vi bruker.

## Instruksjoner til kjøring av programmet

1. Åpne "Main.py"
2. Kjør programmet og følg instruksjonene i terminalen. Husk å alltid starte en kommando med "-"! Først kjør steg 3 og 4:
3. -"start": Oppretter databasen, med tilhørende tabeller.
4. "-1": Fyller databasen med eksempeldata (brukstilfelle 1,2, 3 og 4 (og 6)). 
   - NB! Steg 3 og 4 må være kjørt før du går videre. Deretter kjør steg 5-8 etter hva du ønsker av data.
5. "-5": Finner flytypene og antall fly som er knyttet til et flyselskap (brukstilfelle 5).
6. "-6": Finner ukedag, avganger og ankomster på en flyplass, på en gitt dato etter bruker sine ønkser (brukstilfelle 6).
7. "-7": Bestiller 10 billetter på flyvningen WF1302(TRD-BOO) tirsdag 1.april 2025. (brukstilfelle 7).
8. "-8": Finner ledige seter på en flyvning (brukstilfelle 8). NB! Kommando (-7) må kjøres først for å gi riktig resultat.
 <!--6. "-4": Legger flyvninger for rutene WF1302 (BOO-TDR),
DY753 (TRD-OSL) og SK888 (TRD-BGO-SVG), tirsdag 1. april inn i databasen (brukstilfelle 4)  Denne kommentaren kan fjernes hvis vi rekker å fikse -->

## Fullstendig oversikt over kommandoer i main.py

- 'start' : Lager en ny database. Dette vil initialisere en ny database med tomme tabeller. Denne kommandoen brukes for å starte på nytt.
- 'hjelp' : Printer en liste med oversikt over mulige kommandoer til bruker.
- '-1' : Fyller databasen med 
  - flyplasser (brukstilfelle 1)
  - flyselskaper, flytyper og flye (brukstilfelle 2)
  - Flyruter og proser (brukstilfelle 3)
  - Flyvninger tirsdag 1.april 2025 av rutene WF1302, DY753, SK888 (brukstilfelle 4)
  - To ekstra flyvninger på resterende flyruter pga. antakelser vi har gjort i databasen om at en flyrute må ha registrerte flyvninger
- '-5' : Finn flyselskap, flytypene deres, og antall fly av hver type.
- '-6' : Finn ukedag, avganger og ankomster på en flyplass, på en gitt dato.
- '-7' : Bestill billetter for flyvning 1.april 2025.
- '-8' : Finn ledige seter på en flyvning.
- 'avslutt' : Avslutter programmet.

## Oversikt over filstrukturen

### Python filer

- **Main.py**: En Python-fil som kjører programmet i terminalen, hvor brukeren kan interagere med programmet.
- **InitializeFlytransport.py**: En Python-fil som leser fra "Insertion.sql"-filen og mater dataen inn i "Flydatabase.db".
- **BestillBilletter.py**: En Python-fil som leser fra "BestillBilletter.sql"-filen og mater dataen inn i "Flydatabase.db". Ettersom et bilettjkøp må være knyttet til en kunde, gjennom fremmednøkkelen kundenr, la vi inn en kunde i databasen og benytter denne kunden for å kjøpe bilett.
- **FinnFlyrute.py**: Et python program (med bruk SQL) som lar brukeren velge en av flyplassene i databasen, ukedag og om hen vil se avganger eller ankomster slik brukstilfelle 6 ber om. 
- **FinnLedigeSeter.py**: Et python program (med bruk av SQL) som finner ledige seter på en gitt delflyvning som svar på brukstilfelle 8.
- **Flytransport.py**: En Python-fil som bruker spørringen lagret i **Flydatabase.sql** og legger tabellene inn i databasen.
- **SettInnRaderOgSeter.py**: En Python fil som setter inn data i Sete-tabellen og Rad-tabellen ved hjelp av SQL spørringer. Nødvendig for å finne ledige seter i brukstilfelle 8.

### SQL filer

- **Flydatabase.sql**: Dette er en SQL-fil som lager alle tabellene i databasen vår. 
- **Insertion.sql**: Dette er en SQL-fil som setter inn data, som svar på brukstilfelle 1-4. Noe data s
- **BestillBilletter.sql**: Dette er en SQL-fil som setter inn billettbestillingen som oppgavebeskrivelsen ber om i brukstilfelle 7. Vi valgte også å sette inn to ekstra flyvninger for flyrutene WF1311 og SK332 selv om ikke brukstilfelle 4 ba om det, fordi vi i vår database har antatt at en flyrute ikke kan eksistere i databasen uten å være tilknyttet en flyvning. Dette kommer frem av kardinalitetene mellom flyrute og flyvning i ER-diagrammet vi leverte i del 1.
- **FlytyperIFlyselskap.sql**: Dette er en SQL-fil som finner flyselskap, deres tilhørende flytyper, og antallet fly av hver type som svar på brukstifelle 5.
- **FlytyperIFlyselskap.py**: En Python-fil som bruker en spørring lagret i **FlytyperIFlyselskap.sql**, og printer ut resultatet av spørringen til bruker.

### Annet

- **Flydatabase.db**: Dette er en tom databasefil, som opprettes når man skriver inn "-start" kommadoen når man kjører programmet.







