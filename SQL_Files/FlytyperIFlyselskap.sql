SELECT 
    FlytyperIFlyselskap.Flyselskapskode AS Flyselskap, 
    Fly.Flytypenavn AS Flytype, 
    COUNT(*) AS AntallFly
FROM 
    FlytyperIFlyselskap
INNER JOIN 
    Fly ON FlytyperIFlyselskap.Flytypenavn = Fly.Flytypenavn
GROUP BY 
    FlytyperIFlyselskap.Flyselskapskode, Fly.Flytypenavn;                                          