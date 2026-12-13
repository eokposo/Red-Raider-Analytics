
from pathlib import Path
import sqlite3
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "data" / "red_raider_analytics.db"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

print("RED RAIDER ANALYTICS - STATISTICS VALIDATION")
print("=" * 55)

checks = []

def check(name, condition):
    passed = bool(condition)
    checks.append(passed)
    print(f"[{'PASS' if passed else 'FAIL'}] {name}")


with sqlite3.connect(DB_PATH) as conn:

    attacking = pd.read_sql_query(
        "SELECT * FROM player_attacking", conn
    )

    goalkeepers = pd.read_sql_query(
        "SELECT * FROM goalkeeper_stats", conn
    )

    players = pd.read_sql_query(
        "SELECT * FROM player_discipline", conn
    )

    teams = pd.read_sql_query(
        "SELECT * FROM team_discipline", conn
    )

    reporting = pd.read_sql_query(
        "SELECT * FROM division_reporting", conn
    )

    rankings = pd.read_sql_query(
        "SELECT * FROM player_performance_rankings", conn
    )

    standings = pd.read_sql_query(
        "SELECT * FROM official_standings", conn
    )

    # Record counts
    check("54 attacking records", len(attacking) == 54)
    check("12 goalkeeper records", len(goalkeepers) == 12)
    check("30 player discipline records", len(players) == 30)
    check("16 team discipline records", len(teams) == 16)
    check("Both divisions represented", len(reporting) == 2)

    # Metric calculations
    check(
        "Goal contributions calculated correctly",
        (
            attacking["goal_contributions"] ==
            attacking["goals"] + attacking["assists"]
        ).all()
    )

    check(
        "Valid goalkeeper clean sheet percentages",
        goalkeepers["clean_sheet_percentage"].between(0, 100).all()
    )

    check(
        "Player card totals calculated correctly",
        (
            players["total_cards"] ==
            players["yellow_cards"] + players["red_cards"]
        ).all()
    )

    check(
        "Team card totals calculated correctly",
        (
            teams["total_cards"] ==
            teams["yellow_cards"] + teams["red_cards"]
        ).all()
    )

    # Disciplinary reconciliation
    team_cards = teams.groupby(
        ["season", "division"]
    )[["yellow_cards", "red_cards"]].sum().reset_index()

    comparison = reporting.merge(
        team_cards,
        on=["season", "division"],
        suffixes=("_published", "_calculated"),
        validate="one_to_one"
    )

    check(
        "Yellow card totals reconcile",
        len(comparison) == len(reporting) and
        (
            comparison["yellow_cards_published"] ==
            comparison["yellow_cards_calculated"]
        ).all()
    )

    check(
        "Red card totals reconcile",
        len(comparison) == len(reporting) and
        (
            comparison["red_cards_published"] ==
            comparison["red_cards_calculated"]
        ).all()
    )

    # Reporting coverage
    check(
        "Goal reporting gaps calculated correctly",
        (
            reporting["goal_reporting_gap"] ==
            reporting["team_goals_standings"] -
            reporting["player_goals_recorded"]
        ).all()
    )

    # Compare published team goal totals with standings
    standings_goals = standings.groupby(
        ["season", "division"]
    )["goals_for"].sum().reset_index()

    goal_comparison = reporting.merge(
        standings_goals,
        on=["season", "division"],
        validate="one_to_one"
    )

    check(
        "Published team goals reconcile with standings",
        len(goal_comparison) == len(reporting) and
        (
            goal_comparison["team_goals_standings"] ==
            goal_comparison["goals_for"]
        ).all()
    )

    # Ranking validation
    check(
        "All attacking players ranked",
        len(rankings) == len(attacking)
    )

    expected_ranks = rankings.groupby(
        ["season", "division"]
    )["goal_contributions"].rank(
        method="min", ascending=False
    )

    check(
        "Contribution rankings and ties correct",
        (rankings["contributions_rank"] == expected_ranks).all()
    )

    # Export validation
    expected_files = [
        "player_attacking_clean.csv",
        "goalkeeper_stats_clean.csv",
        "player_discipline_clean.csv",
        "team_discipline_clean.csv",
        "division_reporting_clean.csv",
        "player_rankings.csv"
    ]

    check(
        "All six processed datasets exported",
        all(
            (PROCESSED_DIR / file).exists()
            for file in expected_files
        )
    )

print("\nVALIDATION SUMMARY")
print("=" * 55)
print(f"Validation score: {sum(checks)}/{len(checks)}")

if all(checks):
    print("All statistics validation checks passed.")
    print("Statistics ready for Power BI integration.")
else:
    print("Review failed checks before dashboard integration.")
    raise SystemExit(1)
