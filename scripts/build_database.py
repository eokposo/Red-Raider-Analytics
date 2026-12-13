import sqlite3
import pandas as pd
from pathlib import Path

# Define project paths
ROOT = Path(__file__).resolve().parent.parent

MATCHES_FILE = ROOT / "data" / "processed" / "matches_clean.csv"
STANDINGS_FILE = ROOT / "data" / "raw" / "official_standings.csv"
INCOMPLETE_FILE = ROOT / "data" / "processed" / "incomplete_fixtures.csv"
DB_FILE = ROOT / "data" / "red_raider_analytics.db"

# Load datasets
matches = pd.read_csv(MATCHES_FILE)
standings = pd.read_csv(STANDINGS_FILE)
incomplete = pd.read_csv(INCOMPLETE_FILE)

# Validate official standings
if standings.isnull().any().any():
    raise ValueError("Missing values in official standings")

if standings.duplicated(["season", "division", "team"]).any():
    raise ValueError("Duplicate team records")

if not (
    standings["played"] ==
    standings["wins"] + standings["losses"] + standings["draws"]
).all():
    raise ValueError("Inconsistent match totals")

# Create and populate database
with sqlite3.connect(DB_FILE) as conn:

    matches.to_sql(
        "matches", conn,
        if_exists="replace", index=False
    )

    standings.to_sql(
        "official_standings", conn,
        if_exists="replace", index=False
    )

    incomplete.to_sql(
        "incomplete_fixtures", conn,
        if_exists="replace", index=False
    )

    # Create database indexes
    conn.executescript("""
        CREATE UNIQUE INDEX idx_match_id
        ON matches(match_id);

        CREATE INDEX idx_home_team
        ON matches(home_team);

        CREATE INDEX idx_away_team
        ON matches(away_team);

        CREATE UNIQUE INDEX idx_standings_team
        ON official_standings(season, division, team);
    """)

    print("RED RAIDER ANALYTICS DATABASE")
    print("=" * 40)

    print("\nDatabase tables:")
    print(pd.read_sql_query("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table';
    """, conn).to_string(index=False))

    print("\nMatch summary:")
    print(pd.read_sql_query("""
        SELECT
            COUNT(*) AS total_matches,
            SUM(total_goals) AS total_goals,
            ROUND(AVG(total_goals), 2) AS avg_goals
        FROM matches;
    """, conn).to_string(index=False))

    print("\nOfficial standings:")
    print(pd.read_sql_query("""
        SELECT division, official_rank, team, played, points
        FROM official_standings
        ORDER BY division, official_rank;
    """, conn).to_string(index=False))

    print("\nIncomplete fixtures:")
    print(pd.read_sql_query("""
        SELECT date, home_team, away_team, status
        FROM incomplete_fixtures;
    """, conn).to_string(index=False))

print(f"\nDatabase updated: {DB_FILE}")
