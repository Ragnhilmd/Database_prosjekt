# Brukstilfelle 5
import sqlite3


# Må endre på spørringen, slik at vi får ut navn på flyselskap istedenfor flyselskapskode

def findCompanyFleet():
    try: 
        conn = sqlite3.connect('Flydatabase.db')
        cursor = conn.cursor()
        cursor.execute(f"""SELECT FlytyperIFlyselskap.Flyselskapskode, Flytype.Navn, COUNT(Fly.RegNr) AS AntallFly
                            FROM FlytyperIFlyselskap 
                            INNER JOIN Fly ON Fly.Flyselskapskode = FlytyperIFlyselskap.Flyselskapskode
                            INNER JOIN Flytype ON Fly.Flytypenavn = Flytype.Navn
                            GROUP BY FlytyperIFlyselskap.Flyselskapskode, Flytype.Navn
                                            """) 
        result = cursor.fetchall()
        print(result)
        return result
    except sqlite3.Error as e:
        print(f"An error occured {e}")
    finally:
            conn.close()
        
    