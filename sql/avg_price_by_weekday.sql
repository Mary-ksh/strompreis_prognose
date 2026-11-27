-- Durchschnittlicher Day-ahead-Preis pro Wochentag (deutsche Zeit).
-- weekday_local: 0 = Montag ... 6 = Sonntag
SELECT
    weekday_local AS weekday_nr,
    CASE weekday_local
        WHEN 0 THEN 'Montag'
        WHEN 1 THEN 'Dienstag'
        WHEN 2 THEN 'Mittwoch'
        WHEN 3 THEN 'Donnerstag'
        WHEN 4 THEN 'Freitag'
        WHEN 5 THEN 'Samstag'
        WHEN 6 THEN 'Sonntag'
    END                          AS weekday,
    ROUND(AVG(price_eur_mwh), 2) AS avg_price_eur_mwh,
    COUNT(DISTINCT date_local)   AS n_days
FROM prices
GROUP BY weekday_local
ORDER BY weekday_local;
