import sqlite3
conn = sqlite3.connect("Flydatabase.db")
cursor = conn.cursor()

def hent_flytype_for_rute(rutenr):
    query = """
        SELECT FlytypePaaRute
        FROM Flyrute
        WHERE Flyrutenr = ?
    """
    cursor.execute(query, (rutenr,))
    results = cursor.fetchall()

    if results:
        return results[0][0]  
    else:
        return None

def hent_flyvninger(dato, flyrutenummer):

    query = """
            SELECT f.Lopenummer, f.FlyruteNr, f.Dato, d.Startflyplass, d.Sluttflyplass, d.delflyvningID
            FROM Flyvning f
            JOIN Delflyvning d ON f.Lopenummer = d.FlyvningLopNr
            JOIN Flyrute fr ON f.FlyruteNr = fr.Flyrutenr
            WHERE f.Dato = ? AND f.FlyruteNr = ?
    """
    cursor.execute(query, (dato, flyrutenummer))
    result = cursor.fetchall()
    print(result)
    return result

def hent_ledige_seter(flytype, delflyvingsID):
    query = """
           SELECT CAST(r.RadNr AS TEXT) || s.SeteNr AS Setevalg
           FROM Sete s
           JOIN Rad r ON s.RadID = r.RadID
           WHERE r.Flytypenavn =  ?
	       AND Setevalg NOT IN (
		   SELECT Setevalg
		   FROM DelFlyvningBillett
		   JOIN Flybillett f ON DelFlyvningBillett.BillettID = f.BillettID
		   JOIN Delflyvning d ON DelFlyvningBillett.DelflyvID = d.DelflyvningID
           WHERE DelflyvningID = ?
        )
    """
    cursor.execute(query, (flytype, delflyvingsID))
    results = cursor.fetchall()
    for row in results:
        print(row)
    return results

def hent_seter_flytype(flytype):
    query = """
        SELECT Setevalg
		   FROM DelFlyvningBillett
		   JOIN Flybillett ON DelFlyvningBillett.BillettID = Flybillett.BillettID
		   JOIN Delflyvning ON DelFlyvningBillett.DelflyvID = Delflyvning.DelflyvningID
            """
    cursor.execute(query, (flytype, ))
    results = cursor.fetchall()
    for row in results:
        print(row)
    return results
"""
    Sender inn flytype
    Hente sete for riktig flytype
    Where sete not in (
    )

    Først jobbe med select ned til where først
    Deretteer jobbe med setevalg separat
    Deretter sette sammen
    Lag en minitest for å konkatinere 
    Convert(RadNr, CHAR(3)) - test dette med enkle data 

    AND r.radNr + s.Setenr + "" NOT IN (
                SELECT Setevalg
                FROM Billettkjop
                WHERE DelflyvningID = (
                SELECT DelflyvningID
                FROM Flyvning
                WHERE DelflyvningID= ? AND Dato= ?
"""
