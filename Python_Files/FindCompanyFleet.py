# Brukstilfelle 5
import sqlite3

def findCompanyFleet():
    try: 
        conn = sqlite3.connect('Flydatabase.db')
        cursor = conn.cursor()
        cursor.execute(f"""SELECT 
                                FlytyperIFlyselskap.Flyselskapskode AS Flyselskap
                                Fly.Flytypenavn AS Flytype
                                COUNT(*) AS AntallFly
                            FROM 
                                FlytyperIFlyselskap
                            INNER JOIN
                                Fly ON FlytyperIFlyselskap.Flytypenavn = Fly.Flytypenavn
                            GROUP BY
                                FlytyperIFLyselskap.Flyselskapskode, Fly.Flytypenavn
                                            """) 
        result = cursor.fetchall()
        print(result)
        return result
    except sqlite3.Error as e:
        print(f"An error occured {e}")
    finally:
            conn.close()
        
    