# Brukstilfelle 5
import sqlite3

#Leser "Insertion.sql-filen og mater dataen inn i databasen"
def FinnFlyselskapsflåte():
    try:
        conn = sqlite3.connect("Flydatabase.db")
        cursor = conn.cursor()

        with open("./SQL_Files/FlytyperIFlyselskap.sql", "r") as sqFile:
            sqlString = sqFile.read()

        cursor.executescript(sqlString)
        conn.commit()

    except sqlite3.Error as e:
        print(f"En feil oppstod: {e}")
    finally:
        conn.close()