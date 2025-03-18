import sqlite3
from Python_Files.Flytransport import createDatabase
from Python_Files.InitializeFlytransport import initializeDatabase
from Python_Files.FinnFlyrute import find_flyruter
from Python_Files.BestillBilletter import bestillBilletter
from Python_Files.FlytyperIFlyselskap import FinnFlyselskapsflaate


""" def display_airports(conn):
    create_connection()
    print("Select the airport you want to departure from:")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM Flyplass")
    flyplasser = cursor.fetchall()

    if flyplasser:
        for flyplass in flyplasser:
            print(flyplass)
    else:
        print("Ingen flyplasser funnet")
        """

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
                print ("Innmating av data var vellykket")
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)


        elif valg == "-5":
            print("Finner flyselskap, og deres tilhørende flytyper og antall fly")
            try:
                flaate = FinnFlyselskapsflaate()
                if flaate:
                    for fly in flaate:
                        print(flaate)
                else:
                    print("Finner ingen flåter")
            except sqlite3.Error as message:
                print("En feil oppstod: ", message)
             
        elif valg == "-6":
            print("Finn ukedag, avganger og ankomster på en flyplass, på en gitt dato.")
            flyplasskode = input("Skriv inn flyplasskode: ")
            ukedag = input("Skriv inn ukedag (f.eks. 1 for mandag): ")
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

        elif valg == "-hjelp":
            hjelp()    
        elif valg =="-avslutt":
            print("Farvel!")
            break
        else:
            print("Uriktig input, vennligst prøv igjen")

    # Hjelpekommandoer
    def hjelp():
        print("'-start' : Lager en ny tabase. Dette vil initialisere en ny database med tomme tabeller. \nDenne kommandoen brukes for å starte på nytt.")
        print("'-1' : Fyller databasen med flyplasser")
        print("'-2' : Fyller databasen med flytyper, flyselskap og flyflåter.")
        print("'-3' : Fyller databasen med eksisterende flyruter, og delflyvninger.")
        print("'-4' : Legger til flyvninger for tirsdag 1. april, 2025.")
        print("'-5' : Finn Flyselskap, flytypene deres, og antall fly av hver type.")
        print("'-6' : Finn ukedag, avganger og ankomster på en flyplass, på en gitt dato.")
        print("'-7' : Bestill billetter for flyvning 1.april 2025.")
        print("'-8' : Finn ledige seter på en flyvning.")
            

main()
