import sqlite3

def createDatabase():
    connection = sqlite3.connect("./Flydatabase.db")
    cursor = connection.cursor()

    FlydatabaseSQLFile = open("./SQL_Files/Flydatabase.sql", "r")
    sqlString = FlydatabaseSQLFile.read()
    FlydatabaseSQLFile.close()

    sqlQueries = sqlString.split(";")

    for query in sqlQueries:
        try:
            cursor.execute(query)
            connection.commit()
        except sqlite3.OperationalError as message:
            print("Command skipped: ", message)
    
    connection.close()
    print("Databasen ble initialisert riktig!")
