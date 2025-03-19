# Brukstilfelle 5
import sqlite3

#Leser "Insertion.sql-filen og mater dataen inn i databasen"
def FinnFlyselskapsflaate():
    try:
        conn = sqlite3.connect("Flydatabase.db")
        cursor = conn.cursor()

        with open("./SQL_Files/FlytyperIFlyselskap.sql", "r") as sqFile:
            sqlString = sqFile.read()

        cursor.execute(sqlString)
        
        result = cursor.fetchall()
        
        if result:
            for row in result:
                print (row)
        else:
            print("Finner ingen flåter")

    except sqlite3.Error as e:
        print(f"En feil oppstod: {e}")
        return None
    finally:
        conn.close()