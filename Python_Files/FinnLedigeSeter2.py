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

def hent_opptatte_seter(flytype, delflyvingsID):
    query = """
           SELECT CAST(r.RadNr AS TEXT) || s.SeteNr AS Setevalg
           FROM Sete s
           JOIN Rad r ON s.RadID = r.RadID
           WHERE r.Flytypenavn =  ?
	       AND Setevalg IN (
		   SELECT Setevalg
		   FROM DelFlyvningBillett
		   JOIN Flybillett f ON DelFlyvningBillett.BillettID = f.BillettID
		   JOIN Delflyvning d ON DelFlyvningBillett.DelflyvID = d.DelflyvningID
           WHERE DelflyvningID = ?
        )
    """
    cursor.execute(query, (flytype, delflyvingsID))
    results = cursor.fetchall()
    
    return results

def hent_seter_flytype(flytype):
    query = """
        SELECT RadNr, SeteNr, RadVedNodutgang
		   FROM Rad
		   JOIN Sete ON Sete.RadID = Rad.RadID 
           WHERE Flytypenavn = ?
            """
    cursor.execute(query, (flytype, ))
    results = cursor.fetchall()
    seter = []
    seter_i_rad = []
    nodutganger = []
    denne_raden = 1


    for rad, sete, utgang in results:
        if rad != denne_raden:
            if seter_i_rad:
                seter.append(seter_i_rad)
            seter_i_rad = []
            denne_raden = rad
        seter_i_rad.append(f"{rad}{sete}")
        if utgang and rad not in nodutganger:
            nodutganger.append(rad)
    seter.append(seter_i_rad)
    return seter, nodutganger


def print_formaterte_seter(opptatte_seter, seter, nodutgang):

    # Skift ut opptatte seter med XX eller XXX
    for r, rad in enumerate(seter):
        for s, sete in enumerate(rad):
            if sete in opptatte_seter:
                if r < 10:
                    seter[r][s] = "XX" 
                else:
                    seter[r][s] = "XXX"

    # Konstanter
    LINJEBREDDE = 24 
    SEPARATOR = " " * 11 + "-" * (LINJEBREDDE + 4) 
    UTGANGVENSTRE = "NØDUTGANG<-"
    UTGANGHØYRE = "->NØDUTGANG"
    SPACING = len(UTGANGHØYRE)

    print(f"{SEPARATOR}")

    for rad in range(1, len(seter) + 1):
        sete_bokstav = seter[rad - 1]

        if len(seter[rad - 1]) <= 2: 
            # Egen formattering for første rad
            sete_nr = f"{sete_bokstav[0]} ---- {sete_bokstav[1]}"
            print(f'{" " * SPACING}| {sete_nr.center(LINJEBREDDE)} |{" " * SPACING}') 
        else:
            if(rad in nodutgang):
                sete_nr = f'{sete_bokstav[0]}, {sete_bokstav[1]} ---- {sete_bokstav[2]}, {sete_bokstav[3]}'
                print(f'{UTGANGVENSTRE}| {sete_nr.center(LINJEBREDDE)} |{UTGANGHØYRE}') 
            else:
                sete_nr = f'{sete_bokstav[0]}, {sete_bokstav[1]} ---- {sete_bokstav[2]}, {sete_bokstav[3]}'
                print(f'{" " * SPACING}| {sete_nr.center(LINJEBREDDE)} |{" " * SPACING}') 

    print(f"{SEPARATOR}")





