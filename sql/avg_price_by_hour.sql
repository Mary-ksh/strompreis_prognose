-- Durchschnittlicher Day-ahead-Preis pro Stunde des Tages (deutsche Zeit).
-- Eine Stunde hat 4 Viertelstunden. Wir mitteln über alle Viertelstunden im Zeitraum.
SELECT
    hour_local                   AS hour,
    ROUND(AVG(price_eur_mwh), 2) AS avg_price_eur_mwh,
    ROUND(MIN(price_eur_mwh), 2) AS min_price_eur_mwh,
    ROUND(MAX(price_eur_mwh), 2) AS max_price_eur_mwh,
    COUNT(*)                     AS n_values
FROM prices
GROUP BY hour_local
ORDER BY hour_local;