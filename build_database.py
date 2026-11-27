
import sqlite3
from pathlib import Path

import panda as pd

PROJECT_DIR = Path(__file__).resolve().parent
CSV_PATH = PROJECT_DIR / "data" / "raw" / "prices_DE-LU_2025-11_bis_2026-10.csv"
DB_PATH = PROJECT_DIR / "data" / "strompreis.db"

# Wir legen die Tabelle selbst an, damit wir Datentypen und Primärschlüssel bestimmen.
CREATE_TABLE = """
CREATE TABLE prices (
    timestamp_utc   TEXT PRIMARY KEY,  -- Beginn der Viertelstunde in UTC (eindeutig)
    timestamp_local TEXT NOT NULL,     -- dieselbe Zeit in deutscher Zeit, zum Lesen
    date_local      TEXT NOT NULL,     -- Datum in deutscher Zeit, z. B. 2026-03-29
    hour_local      INTEGER NOT NULL,  -- Stunde in deutscher Zeit, 0 bis 23
    weekday_local   INTEGER NOT NULL,  -- Wochentag: 0 = Montag ... 6 = Sonntag
    price_eur_mwh   REAL               -- Day-ahead-Preis in EUR/MWh
);
"""


def prepare_table(df: pd.DataFrame) -> pd.DataFrame:
    """Baut aus der CSV-Tabelle die Tabelle für die Datenbank."""
    utc = pd.to_datetime(df["timestamp_utc"], utc=True)
    local = utc.dt.tz_convert("Europe/Berlin")

    return pd.DataFrame({
        "timestamp_utc": utc.dt.strftime("%Y-%m-%d %H:%M:%S"),
        "timestamp_local": df["timestamp_local"],
        "date_local": local.dt.strftime("%Y-%m-%d"),
        "hour_local": local.dt.hour,
        "weekday_local": local.dt.dayofweek,  # pandas: Montag = 0
        "price_eur_mwh": df["price_eur_mwh"],
    })


def main() -> None:
    if not CSV_PATH.exists():
        raise FileNotFoundError(f"{CSV_PATH} fehlt - bitte zuerst fetch_prices_year.py ausführen.")

    table = prepare_table(pd.read_csv(CSV_PATH))

    con = sqlite3.connect(DB_PATH)
    try:
        # Tabelle jedes Mal neu anlegen: So kann man das Skript beliebig oft starten.
        con.execute("DROP TABLE IF EXISTS prices")
        con.execute(CREATE_TABLE)
        table.to_sql("prices", con, if_exists="append", index=False)
        con.commit()

        rows, first_day, last_day = con.execute(
            "SELECT COUNT(*), MIN(date_local), MAX(date_local) FROM prices"
        ).fetchone()
    finally:
        con.close()  # Verbindung immer schließen, sonst bleibt die Datei unter Windows gesperrt

    print(f"Datenbank: {DB_PATH}")
    print(f"Tabelle 'prices': {rows} Zeilen, {first_day} bis {last_day}")


if __name__ == "__main__":
    main()