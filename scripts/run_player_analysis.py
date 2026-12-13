
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "red_raider_analytics.db"
SQL_DIR = BASE_DIR / "sql"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

print("RED RAIDER ANALYTICS - PLAYER ANALYSIS")
print("=" * 55)

with sqlite3.connect(DB_PATH) as conn:

    # Create SQL player rankings view
    sql = (SQL_DIR / "player_rankings.sql").read_text(
        encoding="utf-8"
    )

    conn.executescript(sql)

    # Retrieve player rankings
    rankings = pd.read_sql_query("""
        SELECT *
        FROM player_performance_rankings
        ORDER BY division, contributions_rank, player_name
    """, conn)

    # Validate record count
    expected_count = conn.execute("""
        SELECT COUNT(*) FROM player_attacking
    """).fetchone()[0]

    if len(rankings) != expected_count:
        raise ValueError("Player ranking record mismatch")

    print(f"[PASS] Player rankings: {len(rankings)} records")

    # Export rankings for Power BI
    output = PROCESSED_DIR / "player_rankings.csv"

    rankings.to_csv(output, index=False)

    print(f"[SAVED] {output.name}")

    # Display division leaders
    for division in rankings["division"].unique():

        players = rankings[
            rankings["division"] == division
        ]

        print(f"\n{division.upper()} - TOP GOAL CONTRIBUTORS")
        print("=" * 55)

        print(
            players[[
                "contributions_rank",
                "player_name",
                "team",
                "goals",
                "assists",
                "goal_contributions"
            ]].head(10).to_string(index=False)
        )

    # Display Texas Tech player rankings
    print("\nTEXAS TECH - REPORTED PLAYER PERFORMANCE")
    print("=" * 55)

    texas_tech = rankings[
        rankings["team"] == "Texas Tech"
    ]

    print(
        texas_tech[[
            "player_name",
            "games_played",
            "goals",
            "assists",
            "goal_contributions",
            "assists_rank",
            "contributions_rank"
        ]].to_string(index=False)
    )

print("\nPlayer analysis completed successfully.")
