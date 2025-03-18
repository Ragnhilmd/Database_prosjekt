import sqlite3

def find_flyruter(flyplasskode, ukedag, type):
    conn=sqlite3.connect("Flydatabase.db")
    cursor=conn.cursor()

    # SQL spørring hvis bruker spørr om avganger
    if type == "avganger":
        query= """  
        SELECT f.Flyrutenr, df.Avgangstid, df.Sluttflyplass 
        FROM Flyvning f
        JOIN Delflyvning df on f.Lopenummer = df.FlyvningLopNr
        JOIN Flyrute fr on f.FlyruteNr = fr.Flyrutenr
        WHERE df.Startflyplass = ? AND Ukedagskode LIKE ? 
        """
    elif type == "ankomster":
        query = """
        SELECT f.Flyrutenr, df.Ankomsttid, df.Startflyplass 
        FROM Flyvning f
        JOIN Delflyvning df on f.Lopenummer = df.FlyvningLopNr
        JOIN Flyrute fr on f.FlyruteNr = fr.Flyrutenr
        WHERE df.Sluttflyplass = ? AND Ukedagskode LIKE ? 
        """
    else:
        print("Ugyldig type. Velg 'avganger' eller 'ankomster'.")
    
    cursor.execute(query, (flyplasskode, "%" + ukedag + "%"))
    result = cursor.fetchall()

    if result:
        print(f"Flyruter fra {flyplasskode} på ukedag {ukedag}:")
        for row in result:
            flyrutenr, tid, besokte_flyplass = row
            print(f"Flyrute: {flyrutenr}, Tid: {tid}, Besøkte flyplass: {besokte_flyplass}")
    else:
        print(f"Ingen flyruter funnet for {flyplasskode} på ukedag {ukedag}.")

    
    conn.close()
