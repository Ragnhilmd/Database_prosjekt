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


def printFormaterteSeter(opptatteSeter, seter, nodutgang):

    # Skift ut opptatte seter med XX eller XXX
    for r, rad in enumerate(seter):
        for s, sete in enumerate(rad):
            if sete in opptatteSeter:
                if r < 10:
                    seter[r][s] = "  " 
                else:
                    seter[r][s] = "   "

    # Konstanter
    LINJEBREDDE = 24 
    SEPARATOR = " " * 11 + "-" * (LINJEBREDDE + 4) 
    UTGANGVENSTRE = "NØDUTGANG<-"
    UTGANGHØYRE = "->NØDUTGANG"
    SPACING = len(UTGANGHØYRE)

    print(f"{SEPARATOR}")

    for rad in range(1, len(seter) + 1):
        sete = seter[rad - 1]

        if len(seter[rad - 1]) <= 2: 
            # Egen formattering for første rad
            seteRad = f"{sete[0]}  ---- {sete[1]}"
            print(f"{" " * SPACING}| {seteRad.center(LINJEBREDDE)} |{" " * SPACING}")  
        else:
            if rad < 10:
                if(rad == nodutgang):
                    seteRad = f"{sete[0]}  - {sete[1]}  ---- {sete[2]}  - {sete[3]}"
                    print(f"{UTGANGVENSTRE}| {seteRad.center(LINJEBREDDE)} |{UTGANGHØYRE}") 
                else:
                    seteRad = f"{sete[0]}  - {sete[1]}  ---- {sete[2]}  - {sete[3]}"
                    print(f"{" " * SPACING}| {seteRad.center(LINJEBREDDE)} |{" " * SPACING}") 
            else:
                if(rad == nodutgang):
                    seteRad = f"{sete[0]} - {sete[1]} ---- {sete[2]} - {sete[3]}"
                    print(f"{UTGANGVENSTRE}| {seteRad.center(LINJEBREDDE)} |{UTGANGHØYRE}") 
                else:
                    seteRad = f"{sete[0]} - {sete[1]} ---- {sete[2]} - {sete[3]}"
                    print(f"{" " * SPACING}| {seteRad.center(LINJEBREDDE)} |{" " * SPACING}") 

    print(f"{SEPARATOR}")
printFormaterteSeter(opptatteSeter, seter, nodutgang)

