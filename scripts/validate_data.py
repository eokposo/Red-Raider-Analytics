import sqlite3
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DB_FILE = ROOT / "data" / "red_raider_analytics.db"

with sqlite3.connect(DB_FILE) as conn:

    matches = pd.read_sql_query(
        "SELECT * FROM matches", conn
    )

    performance = pd.read_sql_query(
        "SELECT * FROM team_match_performance", conn
    )

    summary = pd.read_sql_query(
        "SELECT * FROM team_season_summary", conn
    )

    official = pd.read_sql_query(
        "SELECT * FROM official_standings", conn
    )

    reconciliation = pd.read_sql_query(
        "SELECT * FROM standings_reconciliation", conn
    )

    incomplete = pd.read_sql_query(
        "SELECT * FROM incomplete_fixtures", conn
    )

    checks = {
        "Unique match IDs":
            matches["match_id"].is_unique,
    "Correct match ID format":
        matches["match_id"].str.fullmatch(r"M[0-9]{3}").all()
        and incomplete["match_id"].str.fullmatch(r"M[0-9]{3}").all(),
        "Two team records per match":
            len(performance) == 2 * len(matches),

        "Correct records for each fixture":
            (performance.groupby("match_id").size() == 2).all(),

        "All registered teams represented":
            set(summary["team"]) == set(official["team"]),

        "All teams reconciled":
            len(reconciliation) == len(official),

        "Goals scored equal goals conceded":
            performance["goals_for"].sum() ==
            performance["goals_against"].sum(),

        "Goal totals consistent":
            matches["total_goals"].sum() ==
            performance["goals_for"].sum(),

        "Wins equal losses":
            summary["wins"].sum() ==
            summary["losses"].sum(),

        "Team match totals consistent":
            summary["played"].sum() == len(performance),

        "Points calculation correct":
            (
                summary["points"] ==
                3 * summary["wins"] + summary["draws"]
            ).all(),

        "Incomplete fixtures excluded":
            not matches["match_id"].isin(
                incomplete["match_id"]
            ).any(),

        "Only completed matches analyzed":
            (matches["status"] == "Final").all()
    }

    print("RED RAIDER ANALYTICS - DATA VALIDATION")
    print("=" * 45)

    for name, passed in checks.items():
        status = "PASS" if passed else "FAIL"
        print(f"[{status}] {name}")

    passed_count = sum(checks.values())

    print(f"\nValidation score: {passed_count}/{len(checks)}")

    if not all(checks.values()):
        raise ValueError("Data validation failed")

    print("All validation checks passed.")
    print("Dataset ready for dashboard development.")
