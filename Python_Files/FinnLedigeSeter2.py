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
    return cursor.fetchall()
    
def hent_ledige_seter(flytype, delflyvning_id):
    query = """
            SELECT s.SeteNr, r.RadNr, r.RadVedNodutgang
            FROM Sete s
            JOIN Rad r ON s.RadID = r.RadID
            WHERE r.Flytypenavn = ? 
            AND s.Setenr NOT IN (
                SELECT Setevalg
                FROM Billettkjop
                WHERE DelflyvningID = (
                SELECT DelflyvningID
                FROM Flyvning
                WHERE DelflyvningID= ? AND Dato= ?
                )
            )
    """
    cursor.execute(query, (flytype, delflyvning_id))
    return cursor.fetchall()
    

## Må fylle inn tabellen som heter delflyvningbillett. Så billettId fra billettkjøp og delvlyvningID.



