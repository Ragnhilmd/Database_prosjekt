-- SQL script to create the database for prodject part 1 in TDT4145.
-- Created by:
-- Group 130

-- Insert data
-- Brukstilfelle 1
INSERT INTO Flyplass VALUES ('BOO', 'Bodø Lufthavn');
INSERT INTO Flyplass VALUES ('BGO', 'Bergen Lufthavn, Flesland');
INSERT INTO Flyplass VALUES ('OSL', 'Oslo Lufthavn, Gardermoen');
INSERT INTO Flyplass VALUES ('SVG', 'Stavanger Lufthavn, Sola');
INSERT INTO Flyplass VALUES ('TRD', 'Trondheim Lufthavn, Vaernes');

-- Brukstilfelle 2
INSERT INTO Flyselskap VALUES ('WF', 'Wideroe');
INSERT INTO Flyselskap VALUES ('SK', 'SAS');
INSERT INTO Flyselskap VALUES ('DY', 'Norwegian');

INSERT INTO Flytype VALUES ('Boeing 737 800', 186, 1997, 'The Boeing Company');
INSERT INTO Flytype VALUES ('Aurbus a320neo', 180, 2016. 'Airbus group');
INSERT INTO Flytype VALUES ('Dash-8 100', 120, 1984, 'De Havilland Caada');

INSERT INTO FlytyperIFlyselskap VALUES ('WF', 'Dashh-8 100');
INSERT INTO FlytyperIflyselskap VALUES ('SK', 'Airbus a320neo');
INSERT INTO FlytyperIflyselskap VALUES ('DY', 'Boeing 737 800');

INSERT INTO Fly VALUES ('LN-ENU', null, 2015, 'Boeing 737 800', 'DY');
INSERT INTO Fly VALUES ('LN-ENR','Jan Bålsrud', 2018, 'Boeing 737 800', 'DY'),  
INSERT INTO Fly VALUES ('LN-NIQ','Max Manus', 2011, 'Boeing 737 800', 'DY'),
INSERT INTO Fly VALUES ('LN-ENS', null, 2017, 'Boeing 737 800', 'DY');
INSERT INTO Fly VALUES ('SE-RUB','Birger Viking', 2020, 'Airbus a320neo', 'SK'),
INSERT INTO Fly VALUES ('SE-DIR','Nora Viking', 2023, 'Airbus a320neo', 'SK'),
INSERT INTO Fly VALUES ('SE-RUP','Ragnhild Viking', 2024, 'Airbus a320neo', 'SK'),
INSERT INTO Fly VALUES ('SE-RZE','Ebbe Viking', 2024, 'Airbus a320neo', 'SK'),
INSERT INTO Fly VALUES ('LN-WIH','Oslo', 1994, 'Dash-8 100', 'WF'), 
INSERT INTO Fly VALUES ('LN-WIA','Nordland', 1993, 'Dash-8 100', 'WF'),
INSERT INTO Fly VALUES ('LN-WIL','Narvik', 1995, 'Dash-8 100', 'WF')


-- Brukstilfelle 3
INSERT INTO Fyrute VALUES ('WF1311', '12345', null, null, 'WF', 'Dash-8 100');
INSERT INTO Fyrute VALUES ('WF1302', '12345', null, null, 'WF', 'Dash-8 100');
INSERT INTO Fyrute VALUES ('DY753', '1234567', null, null, 'DY', 'Boeing 737 800');
INSERT INTO Fyrute VALUES ('SK332', '1234567', null, null, 'SK', 'Airbus a320neo');
INSERT INTO Fyrute VALUES ('SK888', '12345', null, null, 'SK', 'Airbus a320neo');

INSERT INTO Delflyvning VALUES ('15:15', '16:20', 'TRD', 'BOO', 2018, 899, 599, 1);
INSERT INTO Delflyvning VALUES ('07:35', '08:40', 'BOO', 'TRD', 2018, 899, 599, 2);
INSERT INTO Delflyvning VALUES ('10:20', '11:15', 'TRD', 'OSL', 1500, 1000, 500, 3);
INSERT INTO Delflyvning VALUES ('08:00', '09:05', 'OSL', 'TRD', 1500, 1000, 500, 4);
INSERT INTO Delflyvning VALUES ('10:00', '11:10', 'TRD', 'BGO', 2000, 1500, 800, 5);
INSERT INTO Delflyvning VALUES ('11:40', '12:10', 'BGO', 'SVG', 1000, 700, 350, 5);
INSERT INTO Delflyvning VALUES ('10:00', '12:10', 'TRD', 'SVG', 2200, 1700, 1000, 5);

-- Brukstilfelle 4
INSERT INTO Flyvning VALUE(1, 'planned', '2025-04-01', 'LN-WIH', 'WF1302');
INSERT INTO Flyvning VALUE(3, 'planned', '2025-04-01', 'LN-ENU', 'DY753');
INSERT INTO Flyvning VALUE(5, 'planned', '2025-04-01', 'SE-RUB', 'SK888');


