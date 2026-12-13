import sqlite3
import pandas as pd
from pathlib import Path

# Define project paths
ROOT = Path(__file__).resolve().parent.parent

DB_FILE = ROOT / "data" / "red_raider_analytics.db"
SQL_DIR = ROOT / "sql"
OUTPUT_DIR = ROOT / "data" / "processed"

with sqlite3.connect(DB_FILE) as conn:

    # Create team performance view
    sql = (SQL_DIR / "team_performance.sql").read_text(
        encoding="utf-8"
    )

    conn.executescript(sql)

    # Load team-level match records
    performance = pd.read_sql_query("""
        SELECT *
        FROM team_match_performance
        ORDER BY date, match_id, team;
    """, conn)

    print("RED RAIDER ANALYTICS")
    print("=" * 40)

    print(f"Team-level records: {len(performance)}")
    print(f"Unique teams: {performance['team'].nunique()}")

    # Display Texas Tech performance
    texas_tech = performance[
        performance["team"] == "Texas Tech"
    ]

    print("\nTexas Tech match performance:")
    print(texas_tech[[
        "date",
        "opponent",
        "venue_type",
        "goals_for",
        "goals_against",
        "result",
        "points"
    ]].to_string(index=False))

    # Export team-level dataset
    output_file = OUTPUT_DIR / "team_match_performance.csv"

    performance.to_csv(output_file, index=False)

    print(f"\nDataset exported: {output_file}")
# Generate season-level performance metrics
with sqlite3.connect(DB_FILE) as conn:

    sql = (SQL_DIR / "team_summary.sql").read_text(
        encoding="utf-8"
    )

    conn.executescript(sql)

    summary = pd.read_sql_query("""
        SELECT *
        FROM team_season_summary
        ORDER BY team_division, points DESC, goal_difference DESC;
    """, conn)

    print("\nTEAM SEASON SUMMARY")
    print("=" * 40)

    print(summary[[
        "team_division",
        "team",
        "played",
        "wins",
        "draws",
        "losses",
        "goals_for",
        "goals_against",
        "points",
        "win_percentage"
    ]].to_string(index=False))

    output_file = OUTPUT_DIR / "team_season_summary.csv"

    summary.to_csv(output_file, index=False)

    print(f"\nDataset exported: {output_file}")
# Reconcile official and calculated standings
with sqlite3.connect(DB_FILE) as conn:

    sql = (
        SQL_DIR / "standings_reconciliation.sql"
    ).read_text(encoding="utf-8")

    conn.executescript(sql)

    reconciliation = pd.read_sql_query("""
        SELECT *
        FROM standings_reconciliation
        ORDER BY division, official_rank;
    """, conn)

    print("\nSTANDINGS RECONCILIATION")
    print("=" * 40)

    print(reconciliation[[
        "team",
        "official_played",
        "calculated_played",
        "official_points",
        "calculated_points",
        "points_difference",
        "official_gd_discrepancy",
        "reconciliation_status"
    ]].to_string(index=False))

    output_file = OUTPUT_DIR / "standings_reconciliation.csv"

    reconciliation.to_csv(output_file, index=False)

    print(f"\nDataset exported: {output_file}")
# Analyze cross-divisional performance
with sqlite3.connect(DB_FILE) as conn:

    sql = (SQL_DIR / "division_analysis.sql").read_text(
        encoding="utf-8"
    )

    conn.executescript(sql)

    division_summary = pd.read_sql_query("""
        SELECT *
        FROM cross_divisional_summary
        ORDER BY team_division;
    """, conn)

    print("\nCROSS-DIVISIONAL PERFORMANCE")
    print("=" * 40)

    print(division_summary.to_string(index=False))

    output_file = OUTPUT_DIR / "cross_divisional_summary.csv"

    division_summary.to_csv(output_file, index=False)

    print(f"\nDataset exported: {output_file}")
