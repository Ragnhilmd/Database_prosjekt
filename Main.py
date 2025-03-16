import sqlite3
from Python_Files.FindCompanyFleet import findCompanyFleet
from Python_Files.flytransport import createDatabase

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
    print("For å initialisere databasen, skriv -Start. Husk stor S :-)")
    valg = input("Skriv her : ")
    
    while valg != ("Avslutt"):
        if valg == "Start":
            print("Databasen initialiseres, vent litt...")
            try:
                createDatabase()
            except sqlite3.Error as msg:
                print("An error occurred: ", msg)
            finally:
                return
        elif valg == "5":
            flyselskapsFlåte = findCompanyFleet()
            print(flyselskapsFlåte)
            

main()
