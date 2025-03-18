import sqlite3

def find_flyruter(flyplasskode, ukedag, type):
    conn=sqlite3.connect("Flydatabase.db")
    cursor=conn.cursor()
    if type == "avganger":
        query= """  
        SELECT Flyrutenr, planlagtAvgangstid, Sluttflyplass 
        FROM Flyrute
        WHERE Startflyplass = ? AND Ukedagskode LIKE ? 
        """
    else:
        query = """
        SELECT Flyrutenr, planlagtAnkomsttid, startflyplass FROM Flyrute
        WHERE Sluttflyplass= ? AND Ukedagskode LIKE ? 
        """
    cursor.execute(query, (flyplasskode, "%" + ukedag + "%"))
    results=cursor.fetchall()

    if results:
        for row in results:
            print(row)

    else:
        print("Ingen resultater funnet")
    
    conn.close()
