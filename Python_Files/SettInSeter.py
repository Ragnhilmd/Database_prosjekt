import sqlite3
conn = sqlite3.connect("Flydatabase.db")
cursor = conn.cursor()

def fyll_rad_tabell():
    for RadID in range(1, 31):
        for sete in ['A', 'B', 'C', 'D', 'E', 'F']:
            query = "INSERT INTO sete (SeteNr, RadID) VALUES (?, ?)"
            cursor.execute(query, (sete, RadID))
        
    conn.commit()

    query = "SELECT SeteNr, RadID FROM sete"
    cursor.execute(query)
    rows = cursor.fetchall()  # Fetch all the rows from the result

    # Print each row
    for row in rows:
        print(f"SeteNr: {row[0]}, RadID: {row[1]}")

