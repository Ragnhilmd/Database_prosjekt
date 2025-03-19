# Filstruktur og hvordan kjøre koden
Velkommen til flydatabasen vår. Dette er en manual for hvordan man skal gå frem for å kjøre koden, i tillegg til en oversikt over filene vi bruker.

### Oversikt over filstrukturen
- Flydatabase.db: Dette er en tom databasefil som opprettes når man skriver inn "-start" kommadoen når man kjører programmet.
- Flydatabase.sql: Dette er en SQL-fil som lager alle tabellene i databasen vår. 
- Insertion.sql: Dette er en SQL-fil som setter inn data, som oppgavebeskrivelsen ber om.
- BestillBilletter.sql: Dette er en SQL-fil som setter inn billettbestillingen som oppgavebeskrivelsen ber om.
- FlytyperIFlyselskap.sql: Dette er en SQL-fil som finner flyselskap, deres tilhørende flytyper, og antallet fly av hver type.
- FlytyperIFlyselskap.py: En Python-fil som bruker en spørring lagret i "FlytyperIFlyselskap.sql", og printer ut resultatet av spørringen.
- Main.py: En Python-fil som kjører programmet i terminalen.
- InitializeFlytransport.py: En Python-fil som leser fra "Insertion.sql"-filen og mater dataen inn i "Flydatabase.db".
- BestillBilletter.py: En Python-fil som leser fra "BestillBilletter.sql"-filen og mater dataen inn i "Flydatabase.db".
- FindDepartures.py:
- FinnFlyrute.py:
- FinnLedigeSeter.py:
- Flytransport.py: En Python-fil som
- TODO? KAN LEGGE INN HVILKE FILER SOM LØSER HVILKE BRUKSTILFELLER

### Instruksjoner til kjøring av programmet
1. Åpne "Main.py"
2. Kjør programmet og følg instruksjonene i terminalen. husk å alltid starte en kommando med "-"
3. "-hjelp": Gir deg en liste med gyldige kommandoer.
4. -"start": Lager databasen, med tilhørende tabeller.

Nb! Kommandoen "-1" må kjøres før kommandoene som er listet under.

5. "-1": Fyller databasen med eksempeldata (brukstilfelle 1,2, 3 og 4)
6. "-2":
7. "-3":
8. "-4": Legger flyvninger for rutene WF1302 (BOO-TDR),
DY753 (TRD-OSL) og SK888 (TRD-BGO-SVG), tirsdag 1. april inn i databasen (brukstilfelle 4)
1. "-5": finner flytypene og antall fly som er knyttet til et flyselskap (brukstilfelle 5).
2.  "-6": 
3.  "-7": Booker 10 billetter på flyvningen WF1302(TRD-BOO) tirsdag 1.april 2025. (brukstilfelle 7)
4.  "-8":
5. TODO: SKRIV INN EVENTUELLER STEG SOM MÅ KJØRES FØR ANDRE (EKS 1. MÅ KJØRES FØR 5)