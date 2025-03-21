-- SQL script til databasen fra prosjekt del 1, og brukstilfeller 1 og 2 i TDT4145
-- Laget av:
-- Gruppe 130

-- Insert data
-- Brukstilfelle 1
INSERT INTO Flyplass VALUES ('BOO', 'Bodo Lufthavn');
INSERT INTO Flyplass VALUES ('BGO', 'Bergen Lufthavn, Flesland');
INSERT INTO Flyplass VALUES ('OSL', 'Oslo Lufthavn, Gardermoen');
INSERT INTO Flyplass VALUES ('SVG', 'Stavanger Lufthavn, Sola');
INSERT INTO Flyplass VALUES ('TRD', 'Trondheim Lufthavn, Vaernes');

-- Brukstilfelle 2
INSERT INTO Flyselskap VALUES ('WF', 'Wideroe');
INSERT INTO Flyselskap VALUES ('SK', 'SAS');
INSERT INTO Flyselskap VALUES ('DY', 'Norwegian');

INSERT INTO Flyprodusent VALUES('The Boeing Company', 1916,'USA');
INSERT INTO Flyprodusent VALUES('Airbus group', 1970,'Europe');
INSERT INTO Flyprodusent VALUES('De Havilland Canada', 1928, 'Canada');

INSERT INTO Flytype VALUES ('Boeing 737 800', 186, 1997, 2020, 'The Boeing Company');
INSERT INTO Flytype VALUES ('Airbus a320neo', 180, 2016, null, 'Airbus group');
INSERT INTO Flytype VALUES ('Dash-8 100', 120, 1984, 2005,'De Havilland Canada');

INSERT INTO FlytyperIFlyselskap VALUES ('WF', 'Dash-8 100');
INSERT INTO FlytyperIFlyselskap VALUES ('SK', 'Airbus a320neo');
INSERT INTO FlytyperIFlyselskap VALUES ('DY', 'Boeing 737 800');

INSERT INTO Fly VALUES ('LN-ENU', null, 2015, 'Boeing 737 800', 'DY');
INSERT INTO Fly VALUES ('LN-ENR','Jan Baalsrud', 2018, 'Boeing 737 800', 'DY');
INSERT INTO Fly VALUES ('LN-NIQ','Max Manus', 2011, 'Boeing 737 800', 'DY');
INSERT INTO Fly VALUES ('LN-ENS', null, 2017, 'Boeing 737 800', 'DY');
INSERT INTO Fly VALUES ('SE-RUB','Birger Viking', 2020, 'Airbus a320neo', 'SK');
INSERT INTO Fly VALUES ('SE-DIR','Nora Viking', 2023, 'Airbus a320neo', 'SK');
INSERT INTO Fly VALUES ('SE-RUP','Ragnhild Viking', 2024, 'Airbus a320neo', 'SK');
INSERT INTO Fly VALUES ('SE-RZE','Ebbe Viking', 2024, 'Airbus a320neo', 'SK');
INSERT INTO Fly VALUES ('LN-WIH','Oslo', 1994, 'Dash-8 100', 'WF');
INSERT INTO Fly VALUES ('LN-WIA','Nordland', 1993, 'Dash-8 100', 'WF');
INSERT INTO Fly VALUES ('LN-WIL','Narvik', 1995, 'Dash-8 100', 'WF');

-- Brukstilfelle 3
INSERT INTO Flyrute VALUES ('WF1311', '12345', null, null, 'WF', 'Dash-8 100');
INSERT INTO Flyrute VALUES ('WF1302', '12345', null, null, 'WF', 'Dash-8 100');
INSERT INTO Flyrute VALUES ('DY753', '1234567', null, null, 'DY', 'Boeing 737 800');
INSERT INTO Flyrute VALUES ('SK332', '1234567', null, null, 'SK', 'Airbus a320neo');
INSERT INTO Flyrute VALUES ('SK888', '12345', null, null, 'SK', 'Airbus a320neo');

-- Brukstilfelle 4
INSERT INTO Flyvning VALUES (1, 'planned', '2025-04-01', 'LN-WIH', 'WF1302');
INSERT INTO Flyvning VALUES (3, 'planned', '2025-04-01', 'LN-ENU', 'DY753');
INSERT INTO Flyvning VALUES (5, 'planned', '2025-04-01', 'SE-RUB', 'SK888');

-- Brukstilfelle 6
INSERT INTO Flyvning VALUES (4, 'planned', '2025-04-01', 'LN-WIA', 'WF1311');
INSERT INTO Flyvning VALUES (6, 'planned', '2025-04-01', 'SE-DIR', 'SK332');

-- Brukstilfelle 3
INSERT INTO Delflyvning VALUES (10, 'TRD', 'BOO','15:15','16:20', 2018, 899, 599, 4);
INSERT INTO Delflyvning VALUES (20, 'BOO', 'TRD','07:35', '08:40', 2018, 899, 599, 1);
INSERT INTO Delflyvning VALUES (30, 'TRD', 'OSL','10:20', '11:15', 1500, 1000, 500, 3);
INSERT INTO Delflyvning VALUES (40, 'OSL', 'TRD','08:00', '09:05', 1500, 1000, 500, 6);
INSERT INTO Delflyvning VALUES (50, 'TRD', 'BGO','10:00', '11:10', 2000, 1500, 800, 5);
INSERT INTO Delflyvning VALUES (60, 'BGO', 'SVG','11:40', '12:10', 1000, 700, 350, 5);
INSERT INTO Delflyvning VALUES (70, 'TRD', 'SVG','10:00', '12:10', 2200, 1700, 1000, 5);


