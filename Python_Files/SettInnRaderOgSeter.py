import sqlite3
conn = sqlite3.connect("Flydatabase.db")
cursor = conn.cursor()
radID = 0

sete_layout = {
    "Boeing 737 800": {"seter": ["A", "B", "C", "D", "E", "F"], "rader": 31},
    "Airbus a320neo": {"seter": ["A", "B", "C", "D", "E", "F"], "rader": 30},
    "Dash-8 100": {"seter": ["A", "B", "C", "D"], "rader": 10}
}

def fyll_sete_tabell():
    radID = 1
    for flytype, detaljer in sete_layout.items():
        seter = detaljer["seter"]
        num_rows = detaljer["rader"]
        for rad in range(1, num_rows +1):
            if flytype ==  "Dash-8 100" and rad == 1:
                 for sete in ["C","D"]:
                    query = "INSERT INTO Sete (SeteNr, RadID) VALUES (?, ?)"
                    cursor.execute(query, (sete, radID))
            else:
                for sete in seter:
                    query = "INSERT INTO Sete (SeteNr, RadID) VALUES (?, ?)"
                    cursor.execute(query, (sete, radID))
            radID += 1

            
            conn.commit()

    query = "SELECT SeteNr, RadID FROM Sete"
    cursor.execute(query)
    cursor.fetchall()  # Fetch all the rows from the result


def fyll_rad_tabell():
    radID = 1
    for flytype, detaljer in sete_layout.items():
        antallRader = detaljer["rader"]
        RadVedNodutgang = False

        for rad in range(1, antallRader + 1):
            if (flytype == "Boeing 737 800" and rad == 13) or (flytype == "Airbus a320neo" and (rad == 11 or rad ==12)) or (flytype == "Dash-8 100" and rad == 5):
                RadVedNodutgang = True
            else:
                RadVedNodutgang = False
            query = "INSERT INTO Rad(RadID, RadVedNodutgang, RadNr, Flytypenavn) VALUES (?, ?, ?, ?)"
            cursor.execute(query, (radID, RadVedNodutgang, rad, flytype))
            radID += 1

            conn.commit()
    query = "SELECT RadID, RadVedNodutgang, RadNr, Flytypenavn FROM Rad"
    cursor.execute(query)
    cursor.fetchall()


