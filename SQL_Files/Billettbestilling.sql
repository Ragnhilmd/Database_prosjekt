--Skal fikses på. Skal kun brukes hvis vi får tid til å lage funksjoner til å lage output på billetbestilling

SELECT 
    Billettkjop.KjopRefNr AS Bestilling, 
    Billetter.BillettID AS Billetter, 
    COUNT(*) AS AntallFly
FROM 
    FlytyperIFlyselskap
INNER JOIN 
    Fly ON FlytyperIFlyselskap.Flytypenavn = Fly.Flytypenavn
GROUP BY 
    FlytyperIFlyselskap.Flyselskapskode, Fly.Flytypenavn;  