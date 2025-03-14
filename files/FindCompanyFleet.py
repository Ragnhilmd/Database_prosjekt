# Brukstilfelle 5
import sqlite3

def findCompanyFleet():
    try: 
        conn = sqlite3.connetct('/Flydatabase.db')
        cursor = conn.cursor()
        cursor.execute(f"""SELECT 
        FlytyperIFlyselskap.Flyselskapskode, 
        Flytype.Navn,
        COUNT(Fly.RegNr) AS AntallFly
    FROM 
        FlytyperIFlyselskap 
    INNER JOIN 
        Fly ON FlytyperIFlyselskap.Flyselskapskode = Fly.Flyselskapskode
    INNER JOIN 
        Flytype ON Fly.Flytypenavn = Flytype.Navn
    GROUP BY 
        FlytyperIFlyselskap.Flyselskapskode, 
        Flytype.Navn
    ORDER BY 
        FlytyperIFlyselskap.Flyselskapskode, 
        Flytype.Navn
                       """)   
        result = cursor.fetchall()
    except sqlite3.error as e:
        print(f"An error occured {e}")
    finally:
        conn.close()
    return result