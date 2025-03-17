SELECT FlytyperIFlyselskap.Flyselskapskode, Flytype.Navn, COUNT(Fly.RegNr) AS AntallFly
FROM FlytyperIFlyselskap 
INNER JOIN Fly ON Fly.Flyselskapskode = FlytyperIFlyselskap.Flyselskapskode
INNER JOIN Flytype ON Fly.Flytypenavn = Flytype.Navn
GROUP BY FlytyperIFlyselskap.Flyselskapskode, Flytype.Navn
                                           