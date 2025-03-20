INSERT INTO Kunde VALUES (1, 'Ola', 'Normann', '12345678', 'Ola@example.com', 'Norsk');

--Billettkjop
INSERT INTO Billettkjop VALUES(1, FALSE, 8999, 1);

INSERT INTO Flybillett VALUES (1, 899, '1A','Okonomi', 1);
INSERT INTO Flybillett VALUES (2, 899, '1B','Okonomi', 1);
INSERT INTO Flybillett VALUES (3, 899, '1C','Okonomi', 1);
INSERT INTO Flybillett VALUES (4, 899, '1D','Okonomi', 1);
INSERT INTO Flybillett VALUES (5, 899, '2A','Okonomi', 1);
INSERT INTO Flybillett VALUES (6, 899, '2B','Okonomi', 1);
INSERT INTO Flybillett VALUES (7, 899, '2C','Okonomi', 1);
INSERT INTO Flybillett VALUES (8, 899, '2D','Okonomi', 1);
INSERT INTO Flybillett VALUES (9, 899, '3A','Okonomi', 1);
INSERT INTO Flybillett VALUES (10, 899, '3B','Okonomi', 1);

--fyll relassjonstabellen mellom BillettID og Delflyvning
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (1, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (2, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (3, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (4, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (5, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (6, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (7, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (8, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (9, 20);
INSERT INTO DelFlyvningBillett (BillettID, DelflyvID) VALUES (10, 20);

