import sqlite3
from Python_Files.Flytransport import createDatabase
from Python_Files.InitializeFlytransport import initializeDatabase
from Python_Files.FinnFlyrute import find_flyruter
from Python_Files.BestillBilletter import bestillBilletter
from Python_Files.FlytyperIFlyselskap import FinnFlyselskapsflaate
from Python_Files.FinnLedigeSeter2 import hent_flytype_for_rute, hent_flyvninger, hent_ledige_seter, hent_seter_flytype, hent_opptatte_seter, print_formaterte_seter
from Python_Files.SettInnRaderOgSeter import fyll_sete_tabell, fyll_rad_tabell



def main():
    print("Hei! Velkommen til vårt flytransportdatabase!")
    print("For å initialisere databasen, skriv -start.")
    print("For liste over kommandoer, skriv inn '-hjelp")
    
    while input != ("-avslutt"):
        valg = input("Skriv her: ")

        if valg == "-start":
            print("Databasen initialiseres, vent litt...")
            try:
                createDatabase()
                print("Initialisering av databasen var vellykket")
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)

        elif valg == "-1":
            print ("Mater data inn i databasen")
            try:
                initializeDatabase()
                fyll_sete_tabell()
                fyll_rad_tabell()
                print ("Innmating av data var vellykket")
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)


        elif valg == "-5":
            print("Finner flyselskap, og deres tilhørende flytyper og antall fly")
            try:
                FinnFlyselskapsflaate()
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)
             
        elif valg == "-6":
            print("Finn ukedag, avganger og ankomster på en flyplass, på en gitt dato.")
            flyplasskode = input("Skriv inn flyplasskode: ")
            ukedag = input("Skriv inn ukedag: ")
            type = input("Skriv 'avganger' eller 'ankomster': ")
            try:
                find_flyruter(flyplasskode, ukedag, type)
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)
                
        elif valg == "-7":
            try:
                print("Betiller billetter...")
                bestillBilletter()
                print("Bestillingen gjennomført!")
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)
        
        elif valg == "-8":
            try:
                
                # Finne flytype på flyrute
                rutenr = input("Velg rutenummer: ")
                flytype = hent_flytype_for_rute(rutenr)

                
                if not flytype:
                    print("Flytype ikke funnet for den valgte ruten.")
                    return
                print(f"Flytype for ruten {rutenr} er {flytype}.")

                # Finne flyvning på gitt dato og rutenummer
                dato = input("Velg dato (YYYY-MM-DD): ")
                flyvninger = hent_flyvninger (dato, rutenr)

                if not flyvninger:
                    print("Ingen flyvninger funnet for den valgte datoen og rutenummeret.")  
                    return
                # ledige_seter = hent_ledige_seter(flytype)

                for delflyvning in flyvninger:
                    opptatte_seter = hent_opptatte_seter(flytype, delflyvning[-1])
                    opptatt_seteliste = [item[0] for item in opptatte_seter]

                    alle_seter, nodutganger = hent_seter_flytype(flytype)
                    print(f"{delflyvning[3]} - {delflyvning[4]}")
                    print_formaterte_seter(opptatt_seteliste, alle_seter, nodutganger)

                    

                    
                #hent_seter_flytype(flytype)
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)
        elif valg == "-hjelp":
            hjelp()    
        elif valg =="-avslutt":
            print("Farvel!")
            break
        else:
            print("Uriktig input, vennligst prøv igjen")

            """
                
                # Henter ledige seter for hver delflyvning tilhørende en flyvning
                for flyvning in flyvninger:
                    lopenr = flyvning[0]
                    delflyvning_id = flyvning[5]
                    print(f"\nFlyvning {lopenr} fra {flyvning[3]} til {flyvning[4]} på dato {flyvning[2]}")
            
                    ledige_seter = hent_ledige_seter(delflyvning_id, flytype)

                    if ledige_seter:
                        print("Ledige seter: ")
                        for sete in ledige_seter:
                            print(f"Sete: {sete[0]}, Rad: {sete[1]}, Nødutgang: {'Ja' if sete[2] else 'Nei'}")
                    else:
                        print("Ingen ledige seter på denne delflyvningen")
            """
         

    # Hjelpekommandoer
def hjelp():
    print("'-start' : Lager en ny database. Dette vil initialisere en ny database med tomme tabeller. \nDenne kommandoen brukes for å starte på nytt.")
    print("'-1' : Fyller databasen med flyplasser")
    print("'-2' : Fyller databasen med flytyper, flyselskap og flyflåter.")
    print("'-3' : Fyller databasen med eksisterende flyruter, og delflyvninger.")
    print("'-4' : Legger til flyvninger for tirsdag 1. april, 2025.")
    print("'-5' : Finn Flyselskap, flytypene deres, og antall fly av hver type.")
    print("'-6' : Finn ukedag, avganger og ankomster på en flyplass, på en gitt dato.")
    print("'-7' : Bestill billetter for flyvning 1.april 2025.")
    print("'-8' : Finn ledige seter på en flyvning.")
            

main()