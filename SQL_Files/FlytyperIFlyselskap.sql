SELECT 
    Flyselskap.Navn as Flyselskap, 
    Fly.Flytypenavn AS Flytype, 
    COUNT(*) AS AntallFly
FROM 
    FlytyperIFlyselskap
INNER JOIN 
    Fly ON FlytyperIFlyselskap.Flytypenavn = Fly.Flytypenavn
INNER JOIN
    Flyselskap ON FlytyperIFlyselskap.Flyselskapskode = Flyselskap.Flyselskapskode
GROUP BY 
    Flyselskap.Navn, Fly.Flytypenavn;                                          