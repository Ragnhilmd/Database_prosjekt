
# Brukstilfelle 5
import sqlite3

def findCompanyFleet():
    try: 
        conn = sqlite3.connect('/Flydatabase.db')
        cursor = conn.cursor()
        cursor.execute(f"""
        
                       FROM Flyplass
                       """)   
        result = cursor.fetchall()
        print(result)
    except sqlite3.error as e:
        print(f"An error occured {e}")
    finally:
        conn.close()
    return result