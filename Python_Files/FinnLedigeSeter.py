import sqlite3

def velg_flyvning(på_dato):
    # Koble til databasen
    conn = sqlite3.connect("Flydatabase.db")
    cursor = conn.cursor()

    # Hent flyvninger for den spesifiserte datoen
    query = """
    SELECT f.Lopenummer, f.FlyruteNr, r.Ukedagskode, r.Oppstartsdato, r.Sluttdato, f.FlyRegNr
    FROM Flyvning f
    JOIN Flyrute r ON f.FlyruteNr = r.Flyrutenr
    WHERE f.Dato = ?
    """
    cursor.execute(query, (på_dato,))
    flyvninger = cursor.fetchall()

    if flyvninger:
        print("Velg en flyvning:")
        for idx, row in enumerate(flyvninger, 1):
            print(f"{idx}. Flyvning: {row[0]}, Rute: {row[1]}, Fly: {row[5]}")
        valget = int(input("Skriv inn nummeret på flyvningen: ")) - 1
        valgt_flyvning = flyvninger[valget]
        return valgt_flyvning[0]  # Returner Lopenummer (FlyvningID)
    else:
        print("Ingen flyvninger funnet for den datoen.")
        return None

def hent_delflyvninger(flyvning_id):
    conn = sqlite3.connect("Flydatabase.db")
    cursor = conn.cursor()

    # Hent delflyvninger for den spesifiserte flyvningen
    query = """
    SELECT d.DelflyvningID, d.Startflyplass, d.Sluttflyplass, d.Avgangstid, d.Ankomsttid
    FROM Delflyvning d
    WHERE d.FlyvningLopNr = ?
    """
    cursor.execute(query, (flyvning_id,))
    delflyvninger = cursor.fetchall()

    return delflyvninger

def hent_ledige_seter(delflyvning_id):
    conn = sqlite3.connect("Flydatabase.db")
    cursor = conn.cursor()

    # Hent alle seter på delflyvningen som ikke er bestilt
    query = """
    SELECT s.RadID, s.SeteNr
    FROM Sete s
    LEFT JOIN DelFlyvningBillett d ON s.RadID = d.DelflyvID
    WHERE d.DelflyvID IS NULL AND s.RadID = ?
    """
    cursor.execute(query, (delflyvning_id,))
    ledige_seter = cursor.fetchall()

    return ledige_seter
