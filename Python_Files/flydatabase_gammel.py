import sqlite3

def create_connection():
    conn = sqlite3.connect('flydatabase.sqlite') #Connect to the SQLite database
    print("Successfully connected to the SQLite database")
    cursor = conn.cursor() #Create a cursor object
    return cursor

# Function to create database
def create_database(cursor):
    # Drop tables
    cursor.execute("DROP TABLE IF EXISTS Flyselskap")
    cursor.execute("DROP TABLE IF EXISTS Flyprodusent")
    cursor.execute("DROP TABLE IF EXISTS Flytype")
    cursor.execute("DROP TABLE IF EXISTS FlytyperIFlyseslskap")
    cursor.execute("DROP TABLE IF EXISTS Flyplass")
    cursor.execute("DROP TABLE IF EXISTS Fly")
    cursor.execute("DROP TABLE IF EXISTS Flyrute")
    cursor.execute("DROP TABLE IF EXISTS Rad")
    cursor.execute("DROP TABLE IF EXISTS Sete")
    cursor.execute("DROP TABLE IF EXISTS Flyvning")
    cursor.execute("DROP TABLE IF EXISTS Delflyvning")
    cursor.execute("DROP TABLE IF EXISTS Kunde")
    cursor.execute("DROP TABLE IF EXISTS Billettkjop")
    cursor.execute("DROP TABLE IF EXISTS Flybillett")
    cursor.execute("DROP TABLE IF EXISTS Bagasje")
    cursor.execute("DROP TABLE IF EXISTS FlyvningMellom")
    cursor.execute("DROP TABLE IF EXISTS FlyBygdAv")
    cursor.execute("DROP TABLE IF EXISTS DelFlyvningBillett")
    cursor.execute("DROP TABLE IF EXISTS InnsjekketBagasje")
    cursor.execute("DROP TABLE IF EXISTS HarBagasje")
    cursor.execute("DROP TABLE IF EXISTS HarRute")
    cursor.execute("DROP TABLE IF EXISTS Fordelsprogram")
    cursor.execute("DROP TABLE IF EXISTS FlytypeNasjonalitet")
    cursor.execute("DROP TABLE IF EXISTS FlytyperIFlyselskap")

    # Create tables
    # Creates Flyselskap table
    cursor.execute("""
                CREATE TABLE Flyselskap(
                        Flyselskapskode TEXT PRIMARY KEY,
                        Navn TEXT NOT NULL
    )
    """)

    # Creates Flyprodusent table
    cursor.execute("""
                CREATE TABLE Flyprodusent(
                Navn TEXT PRIMARY KEY,
                StiftelsesAar INTEGER NOT NULL,
                Nasjonalitet TEXT NOT NULL
    )  
    """)

    # Creates Flytype table
    cursor.execute("""
                CREATE TABLE Flytype(
                Navn TEXT PRIMARY KEY,
                AntallSeter INTEGER NOT NULL,
                ForsteProdAar YEAR NOT NULL,
                Produsent TEXT NOT NULL,
                FOREIGN KEY (Produsent) REFERENCES Flyprodusent(Navn)
    )
    """)

    # Creates FlytyperIFlyseslskap table
    cursor.execute("""
                CREATE TABLE FlytyperIFlyselskap(
                Flyselskapskode TEXT NOT NULL,
                Flytypenavn TEXT NOT NULL,
                FOREIGN KEY (Flyselskapskode) REFERENCES Flyselskap(Flyselskapskode),
                FOREIGN KEY (Flytypenavn) REFERENCES Flytype(Navn)
    )
    """)

    # Creates Flyplass table
    cursor.execute("""
                CREATE TABLE Flyplass(
                Flyplasskode TEXT PRIMARY KEY,
                FlyplassNavn TEXT NOT NULL
    )
    """)

    # Creates Fly table
    cursor.execute("""
                CREATE TABLE Fly (
                RegNr TEXT PRIMARY KEY,
                Navn TEXT NOT NULL,
                AarSattIDrift YEAR NOT NULL,
                Flytypenavn TEXT NOT NULL,
                Flyselskapskode TEXT NOT NULL,
                FOREIGN KEY (Flytypenavn) REFERENCES Flytype(Navn),
                FOREIGN KEY (Flyselskapskode) REFERENCES Flyselskap(Flyselskapskode)
    )
    """)
    #Flytype på rute var  skrevet med å i innlevering del 1

    # Creates Flyrute table
    cursor.execute("""
                CREATE TABLE Flyrute(
                FlyruteNr TEXT PRIMARY KEY,
                Ukedagskode INTEGER NOT NULL,
                Oppstartsdato DATE NOT NULL, 
                SluttDato DATE,
                Flyselskapkode TEXT NOT NULL,
                FlytypePaaRute TEXT NOT NULL,
                FOREIGN KEY (Flyselskapkode) REFERENCES Flyselskap(Flyselskapskode),
                FOREIGN KEY (FlytypePaaRute) REFERENCES Flytype(Navn) 
    )
    """)

    #Creates Rad table
    cursor.execute("""
                CREATE TABLE Rad(
                RadID INTEGER PRIMARY KEY,
                RadVedNodutgang BOOLEAN NOT NULL DEFAULT FALSE,
                RadNr INT NOT NULL,
                Flytypenavn TEXT NOT NULL,
                FOREIGN KEY (Flytypenavn) REFERENCES Flytype(Navn)
    )
    """)

    # Creates Sete table
    cursor.execute("""
                CREATE TABLE Sete(
                SeteNr TEXT NOT NULL,
                RadID INTEGER NOT NULL,
                PRIMARY KEY (SeteNr, RadID),
                FOREIGN KEY (RadID) REFERENCES Rad(RadID)
    )
    """)


    #Creates Flyvning table
    cursor.execute("""
                CREATE TABLE Flyvning(
                LopeNummer INTEGER,
                FlyvningStatus TEXT,
                Dato DATE NOT NULL,
                FlyRegNr TEXT NOT NULL,
                FlyruteNr TEXT NOT NULL,
                PRIMARY KEY (LopeNummer, FlyRegNr),
                FOREIGN KEY (FlyRegNr) REFERENCES Fly(RegNr),
                FOREIGN KEY (FlyruteNr) REFERENCES Flyrute(FlyruteNr)
    )
    """)


    # Creates Delflyvning table
    cursor.execute("""
                CREATE TABLE Delflyvning(
                DelflyvningID INTEGER PRIMARY KEY AUTOINCREMENT,
                Startflyplass TEXT NOT NULL,
                SluttFlyplass TEXT NOT NULL,
                Avgangstid TIME NOT NULL,
                Ankomsttid TIME NOT NULL,
                PremiumPris INTEGER NOT NULL,
                OkonomiPris INTEGER NOT NULL,
                BudsjettPris INTEGER NOT NULL, 
                FlyvningLopNr INTEGER NOT NULL,
                FOREIGN KEY (FlyvningLopNr) REFERENCES Flyvning(LopeNummer)
    )
    """)

    # Creates Kunde table
    cursor.execute("""
                CREATE TABLE Kunde(
                KundeNr INTEGER PRIMARY KEY AUTOINCREMENT,
                Fornavn TEXT NOT NULL,
                Etternavn TEXT NOT NULL,
                TelefonNr INTEGER NOT NULL,
                Epost TEXT NOT NULL,
                Nasjonalitet TEXT NOT NULL
    )
    """)

    #Creates Billettkjop table
    cursor.execute("""
                CREATE TABLE Billettkjop(
                KjopRefNr INTEGER PRIMARY KEY AUTOINCREMENT,
                TurRetur BOOLEAN NOT NULL DEFAULT FALSE,
                TotalPris INTEGER NOT NULL,
                KundeNr INTEGER NOT NULL,
                FOREIGN KEY (KundeNr) REFERENCES Kunde(KundeNr)
    )
    """)

    # Creates Flybillett table
    cursor.execute("""
                CREATE TABLE Flybillett(
                BillettID INTEGER PRIMARY KEY AUTOINCREMENT,
                BetaltPris INTEGER NOT NULL,
                Setevalg TEXT NOT NULL,
                Kategori TEXT NOT NULL,
                Refnummer TEXT NOT NULL,
                FOREIGN KEY (Refnummer) REFERENCES Billettkjop(KjopRefNr)
    )
    """)

    # Creates Bagasje table
    cursor.execute("""
                CREATE TABLE Bagasje(
                Regnr INTEGER PRIMARY KEY,
                Vekt INTEGER NOT NULL,
                Innleveringstid TIME NOT NULL
    )
    """)

    # Creates FlyvningMellom table
    cursor.execute("""
                CREATE TABLE FlyvningMellom(
                FlyplasskodeFra TEXT NOT NULL,
                FlyplasskodeTil TEXT NOT NULL,
                FlyvningLopNr INTEGER NOT NULL,
                FaktiskAvgang TIME NOT NULL,
                FaktiskAnkomst TIME NOT NULL,
                FOREIGN KEY (FlyplasskodeFra) REFERENCES Flyplass(Flyplasskode),
                    FOREIGN KEY (FlyplasskodeTil) REFERENCES Flyplass(Flyplasskode),
                    FOREIGN KEY (FlyvningLopNr) REFERENCES Flyvning(LopeNummer)
    )
    """)

    # Creates FlyBygdAv table
    cursor.execute("""
                CREATE TABLE FlyBygdAv(
                RegNr TEXT NOT NULL,
                Serienummer TEXT NOT NULL,
                Produsent TEXT NOT NULL,
                FOREIGN KEY (RegNr) REFERENCES Fly(RegNr),
                FOREIGN KEY (Produsent) REFERENCES Flyprodusent(Navn)
    )
    """)

    # Creates DelFlyvningBillett table
    cursor.execute("""
                CREATE TABLE DelFlyvningBillett(
                BillettID INTEGER,
                DelflyvningID INTEGER NOT NULL,
                FOREIGN KEY (BillettID) REFERENCES Flybillett(BillettID),
                FOREIGN KEY (DelflyvningID) REFERENCES Delflyvning(DelflyvningID)
    )
    """)

    # Creates InnsjekketBagasje table
    cursor.execute("""
                CREATE TABLE InnsjekketBagasje(
                BagasjeRegNr INTEGER,
                DelflyvningID INTEGER NOT NULL,
                FOREIGN KEY (BagasjeRegNr) REFERENCES Bagasje(Regnr),
                FOREIGN KEY (DelflyvningID) REFERENCES Delflyvning(DelflyvningID)
    )
    """)

    # Creates HarBagasje table
    cursor.execute("""
                CREATE TABLE HarBagasje(
                BagasjeRegNr INTEGER,
                BillettID INTEGER NOT NULL,
                FOREIGN KEY (BagasjeRegNr) REFERENCES Bagasje(Regnr),
                FOREIGN KEY (BillettID) REFERENCES Flybillett(BillettID)
    )
    """)

    # Creates HarRute table
    cursor.execute("""
                CREATE TABLE HarRute(
                Flyplasskode TEXT NOT NULL,
                FlyruteNr TEXT NOT NULL,
                FOREIGN KEY (Flyplasskode) REFERENCES Flyplass(Flyplasskode),
                FOREIGN KEY (FlyruteNr) REFERENCES Flyrute(FlyruteNr)
    )
    """)

    # Creates Fordelsprogram table
    cursor.execute("""
                CREATE TABLE Fordelsprogram(
                Kundenr INTEGER NOT NULL,
                Referanse TEXT NOT NULL,
                Flysekskapkode TEXT NOT NULL,
                FOREIGN KEY (Kundenr) REFERENCES Kunde(KundeNr),
                FOREIGN KEY (Flysekskapkode) REFERENCES Flyselskap(Flyselskapskode)
    )
    """)

    # Create FlytypeNasjonalitet table
    cursor.execute(""" 
                CREATE TABLE FlytypeNasjonalitet(
                FlyselskapNavn TEXT NOT NULL,
                FlyselskapNasjonalitet TEXT NOT NULL,
                FOREIGN KEY (FlyselskapNavn) REFERENCES Flyselskap(Navn)
                )
    """)


    # Mangler et par primary keys for et par kombitabeller

    # Inserting values into the correct tables in the database

    # Brukstilfelle 1 (lagt inn i SQL)
    cursor.execute("""INSERT INTO Flyplass (Flyplasskode, FlyplassNavn) VALUES
                ('BOO', 'Bodø Lufthavn'), 
                ('BGO', 'Bergen Lufthavn Flesland'), 
                ('OSL', 'Oslo Lufthavn Gardermoen'), 
                ('SVG', 'Stavanger Lufthavn Sola'), 
                ('TRD', 'Trondheim Lufthavn Værnes')""")

    # Brukstilfelle 2 (Lagt inn i SQL)
    cursor.execute("""INSERT INTO Flyselskap (Flyselskapskode, Navn) VALUES
                ('WF', 'Wideroe'), 
                ('SK', 'SAS'), 
                ('DY', 'Norwegian')""")

    cursor.execute("""INSERT INTO Flytype (Navn, AntallSeter, ForsteProdAar, Produsent) VALUES
                ('Boeing 737 800', 186, 1997, 'The Boeing Company'), 
                ('Airbus a320neo', 180, 2016, 'Airbus Group'), 
                ('Dash-8 100', 120, 1984, 'De Havilland Canada')""")

    cursor.execute("""INSERT INTO FlytyperIFlyselskap (Flyselskapskode, Flytypenavn) VALUES
                ('WF', 'Dash-8 100'), 
                ('SK', 'Airbus a320neo'), 
                ('DY', 'Boeing 737 800')""")

    cursor.execute("""INSERT INTO Fly(RegNr, Navn, AarSattIDrift, Flytypenavn, Flyselskapskode) VALUES 
                ('LN-ENU','NULL', '2015', 'Boeing 737 800', 'DY'),  
                ('LN-ENR','Jan Bålsrud', '2018', 'Boeing 737 800', 'DY'),  
                ('LN-NIQ','Max Manus', '2011', 'Boeing 737 800', 'DY'),  
                ('LN-ENS','NULL', '2017', 'Boeing 737 800', 'DY'),
                ('SE-RUB','Birger Viking', '2020', 'Airbus a320neo', 'SK'),
                ('SE-DIR','Nora Viking', '2023', 'Airbus a320neo', 'SK'),
                ('SE-RUP','Ragnhild Viking', '2024', 'Airbus a320neo', 'SK'),
                ('SE-RZE','Ebbe Viking', '2024', 'Airbus a320neo', 'SK'),
                ('LN-WIH','Oslo', '1994', 'Dash-8 100', 'WF'), 
                ('LN-WIA','Nordland', '1993', 'Dash-8 100', 'WF'),
                    ('LN-WIL','Narvik', '1995', 'Dash-8 100', 'WF')
                """)

    # Brukstilfelle 3 (lagt inn i SQL)
    cursor.execute("""
                    INSERT INTO Flyrute(FlyruteNr, Ukedagskode, Oppstartsdato, Sluttdato, Flyselskapkode, FlytypePaaRute) VALUES
                ('WF1311', '12345', 'NULL', 'NULL', 'WF', 'Dash-8 100'),
                ('WF1302', '12345', 'NULL', 'NULL', 'WF', 'Dash-8 100'),
                ('DY753', '1234567', 'NULL', 'NULL', 'DY', 'Boeing 737 800'),
                ('SK332', '1234567', 'NULL', 'NULL', 'SK', 'Airbus a320neo'),
                ('SK888', '12345', 'NULL', 'NULL', 'SK', 'Airbus a320neo')
                    """)

    cursor.execute(""" 
                    INSERT INTO Delflyvning(Avgangstid, Ankomsttid, Startflyplass, Sluttflyplass, PremiumPris, OkonomiPris, BudsjettPris, FlyvningLopNr) VALUES
                ('15:15', '16:20', 'TRD', 'BOO', '2018', '899', '599', '1'),
                ('07:35', '08:40', 'BOO', 'TRD', '2018', '899', '599', '2'),
                ('10:20', '11:15', 'TRD', 'OSL', '1500', '1000', '500', '3'),
                ('08:00', '09:05', 'OSL', 'TRD', '1500', '1000', '500', '4'),
                ('10:00', '11:10', 'TRD', 'BGO', '2000', '1500', '800', '5'),
                ('11:40', '12:10', 'BGO', 'SVG', '1000', '700', '350', '5'),
                ('10:00', '12:10', 'TRD', 'SVG', '2200', '1700', '1000', '5')
    """)

    # Brukstilfelle 4 (lagt inn i SQL)
    cursor.execute(""" 
                    INSERT INTO Flyvning(Lopenummer, FlyvningStatus, Dato, FlyRegNr, FlyruteNr) VALUES
                ('1', 'planned', '2025-04-01', 'LN-WIH', 'WF1302'),
                ('3', 'planned', '2025-04-01', 'LN-ENU', 'DY753'),
                ('5', 'planned', '2025-04-01', 'SE-RUB', 'SK888')        
    """)

    # Brukstilfelle 5 (lagt inn i python-mappen)
    cursor.execute("""
        SELECT 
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

    # Brukstifelle 8 - denne må fikses
    cursor.execute(""" 
        INSERT INTO Billettkjop(KjopRefNr, TurRetur, Totalpris, KundeNr) VALUES
        ('11', 'False', '899', '111')
    """)

    cursor.execute("""
        INSERT INTO Flybillett(BetaltPris, Setevalg, Kategori, Refnummer) VALUES
        ('899', '24A','okonomi','11')
    """)


    # cursor.execute("SELECT * FROM Flytype")
    rows = cursor
    for row in rows:
        print(row)
