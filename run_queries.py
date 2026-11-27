import sqlite3
from pathlib import Path

import pandas as pd

PROJECT_DIR = Path(__file__).resolve().parent
DB_PATH = PROJECT_DIR / "data" / "strompreis.db"
SQL_DIR = PROJECT_DIR / "sql"


def main() -> None:
    if not DB_PATH.exists():
        raise FileNotFoundError(f"{DB_PATH} fehlt - bitte zuerst build_database.py ausführen.")

    con = sqlite3.connect(DB_PATH)
    try:
        for sql_file in sorted(SQL_DIR.glob("*.sql")):
            query = sql_file.read_text(encoding="utf-8")
            result = pd.read_sql_query(query, con)
            print(f"\n=== {sql_file.name} ===")
            print(result.to_string(index=False))
    finally:
        con.close()


if __name__ == "__main__":
    main()
