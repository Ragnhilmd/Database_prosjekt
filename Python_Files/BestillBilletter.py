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
        result = cursor.fetchall()
        

        if result:
            for index, row in enumerate(result, start=1):
                print(f"Flybillett {index}:")
                print(f"  Price: {row[1]}")
                print(f"  Seat: {row[2]}")
                print(f"  Class: {row[3]}")
                print("-" * 20)  

    except sqlite3.Error as e:
        print(f"En feil oppstod: {e}")
    finally:
        conn.close()