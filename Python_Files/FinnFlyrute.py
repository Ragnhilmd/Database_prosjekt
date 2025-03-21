import sqlite3

def find_flyruter(flyplasskode, ukedag, type):
    conn = sqlite3.connect("Flydatabase.db")
    cursor = conn.cursor()

    # SQL query for departures (avganger)
    if type == "avganger":
        query = """  
        SELECT F.FlyruteNr, DF.Avgangstid, DF.Startflyplass, DF.Sluttflyplass, F.Lopenummer
        FROM Flyvning F
        JOIN Delflyvning DF ON DF.FlyvningLopNr = F.Lopenummer
        JOIN Flyrute FR ON FR.Flyrutenr = F.FlyruteNr
        WHERE DF.Startflyplass = ? AND FR.Ukedagskode LIKE ?
        """
        cursor.execute(query, (flyplasskode, "%" + ukedag + "%"))
     
    # SQL query for arrivals (ankomster)
    elif type == "ankomster":
        query = """
        SELECT F.FlyruteNr, DF.Ankomsttid, DF.Startflyplass, DF.Sluttflyplass, F.Lopenummer 
        FROM Flyvning F
        JOIN Delflyvning DF ON F.Lopenummer = DF.FlyvningLopNr
        JOIN Flyrute FR ON F.FlyruteNr = FR.Flyrutenr
        WHERE DF.Sluttflyplass = ? AND FR.Ukedagskode LIKE ? 
        """
        cursor.execute(query, (flyplasskode, "%" + ukedag + "%"))
    else:
        print("Ugyldig type. Velg 'avganger' eller 'ankomster'.")
        return

    result = cursor.fetchall()

    if result:
        print(f"Flyruter på flyplass {flyplasskode} på ukedag {ukedag}:")

        flight_routes = {}

        for row in result:
            flyrutenr, tid, startflyplass, sluttflyplass, lopenummer = row

            if flyrutenr not in flight_routes:
                flight_routes[flyrutenr] = {
                    "tid": tid,
                    "startflyplass": startflyplass,
                    "sluttflyplass": sluttflyplass,
                    "legs": [(startflyplass, sluttflyplass)],  # First leg
                    "lopnummer": lopenummer,
                }
            else:
                flight_routes[flyrutenr]["legs"].append((startflyplass, sluttflyplass))  # Add new leg

        for flyrutenr, route in flight_routes.items():
            tid = route["tid"]
            startflyplass = route["startflyplass"]
            sluttflyplass = route["sluttflyplass"]
            legs = route["legs"]

            # Format the stopovers (legs) only if there are more than two airports
            route_path = "-".join([leg[1] for leg in legs])  # Only show stopovers if more than two legs
            route_path = f"{startflyplass}-{route_path}"  # Add start airport at the beginning
            
            # Print the formatted result in the desired format
            print(f"Flyrute: {flyrutenr}, Tid: {tid}, {route_path}")
    else:
        print(f"Ingen flyruter funnet for {flyplasskode} på ukedag {ukedag}.")

    conn.close()
