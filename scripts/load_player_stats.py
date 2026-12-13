
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
PROCESSED_DIR = BASE_DIR / "data" / "processed"
DB_PATH = BASE_DIR / "data" / "red_raider_analytics.db"

print("RED RAIDER ANALYTICS - STATISTICS DATABASE")
print("=" * 55)

if not DB_PATH.exists():
    raise FileNotFoundError("Existing database not found")

datasets = {
    "player_attacking": "player_attacking_clean.csv",
    "goalkeeper_stats": "goalkeeper_stats_clean.csv",
    "player_discipline": "player_discipline_clean.csv",
    "team_discipline": "team_discipline_clean.csv",
    "division_reporting": "division_reporting_clean.csv"
}

with sqlite3.connect(DB_PATH) as conn:

    for table, filename in datasets.items():

        df = pd.read_csv(PROCESSED_DIR / filename)

        df.to_sql(
            table,
            conn,
            if_exists="replace",
            index=False
        )

        keys = ["season", "division"]

        if "team" in df.columns:
            keys.append("team")

        if "player_name" in df.columns:
            keys.append("player_name")

        columns = ", ".join(keys)

        conn.execute(f"""
            CREATE UNIQUE INDEX IF NOT EXISTS
            idx_{table}_unique
            ON {table} ({columns})
        """)

        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]

        if count != len(df):
            raise ValueError(f"Record mismatch: {table}")

        print(f"[PASS] {table}: {count} records")

    print("\nDATABASE TABLES")
    print("=" * 55)

    tables = pd.read_sql_query("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name
    """, conn)

    print(tables.to_string(index=False))

    print("\nDISCIPLINARY RECORD RECONCILIATION")
    print("=" * 55)

    reconciliation = pd.read_sql_query("""
        SELECT
            r.division,
            r.yellow_cards AS published_yellows,
            SUM(t.yellow_cards) AS team_yellows,
            r.red_cards AS published_reds,
            SUM(t.red_cards) AS team_reds,
            CASE
                WHEN r.yellow_cards = SUM(t.yellow_cards)
                AND r.red_cards = SUM(t.red_cards)
                THEN 'Match'
                ELSE 'Review Required'
            END AS status
        FROM division_reporting r
        JOIN team_discipline t
            ON r.season = t.season
            AND r.division = t.division
        GROUP BY
            r.season,
            r.division,
            r.yellow_cards,
            r.red_cards
    """, conn)

    print(reconciliation.to_string(index=False))

    conn.commit()

print("\nDatabase updated successfully.")
