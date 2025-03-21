import sqlite3

#Leser "Insertion.sql-filen og mater dataen inn i databasen"
def bestillBilletter():
    try:
        conn = sqlite3.connect("Flydatabase.db")
        cursor = conn.cursor()

        with open("./SQL_Files/BestillBilletter.sql", "r") as sqFile:
            sqlString = sqFile.read()

        cursor.executescript(sqlString)
        conn.commit()

        cursor.execute("SELECT * FROM Flybillett")
        resultat = cursor.fetchall()
        

        if resultat:
            for indeks, rad in enumerate(resultat, start=1):
                print(f"Flybillett {indeks}:")
                print(f"  Pris: {rad[1]}")
                print(f"  Sete:: {rad[2]}")
                print(f"  Kategori: {rad[3]}")
                print("-" * 20)  

    except sqlite3.Error as melding:
        print(f"En feil oppstod: {melding}")
    finally:
        conn.close()