
from pathlib import Path
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DIR = BASE_DIR / "data" / "raw"
PROCESSED_DIR = BASE_DIR / "data" / "processed"

PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

print("RED RAIDER ANALYTICS - PLAYER STATISTICS")
print("=" * 55)

# Load raw datasets
attacking = pd.read_csv(RAW_DIR / "player_attacking_stats.csv")
goalkeepers = pd.read_csv(RAW_DIR / "goalkeeper_stats.csv")
player_discipline = pd.read_csv(RAW_DIR / "player_discipline.csv")
team_discipline = pd.read_csv(RAW_DIR / "team_discipline.csv")
reporting = pd.read_csv(RAW_DIR / "division_reporting_summary.csv")

# Validate team and division names
standings = pd.read_csv(RAW_DIR / "official_standings.csv")

valid_teams = set(zip(
    standings["season"],
    standings["division"],
    standings["team"]
))

datasets = {
    "Attacking": attacking,
    "Goalkeepers": goalkeepers,
    "Player discipline": player_discipline,
    "Team discipline": team_discipline,
    "Division reporting": reporting
}

for name, df in datasets.items():

    # Remove surrounding whitespace
    for column in df.select_dtypes(include=["object", "string"]).columns:
        df[column] = df[column].str.strip()

    # Validate missing values
    if df.isna().any().any():
        raise ValueError(f"Missing values in {name}")

    # Validate numeric values
    numeric = df.select_dtypes(include="number")

    if (numeric < 0).any().any():
        raise ValueError(f"Negative values in {name}")

    # Validate unique records
    keys = ["season", "division"]

    if "team" in df.columns:
        keys.append("team")

    if "player_name" in df.columns:
        keys.append("player_name")

    if df.duplicated(subset=keys).any():
        raise ValueError(f"Duplicate records in {name}")

    # Validate registered teams
    if "team" in df.columns:
        observed_teams = set(zip(
            df["season"],
            df["division"],
            df["team"]
        ))

        if not observed_teams.issubset(valid_teams):
            raise ValueError(f"Unrecognized teams in {name}")

    if "games_played" in df.columns:
        if (df["games_played"] <= 0).any():
            raise ValueError(f"Invalid games played in {name}")

    print(f"[PASS] {name}: {len(df)} records")


# PLAYER ATTACKING METRICS

attacking["goal_contributions"] = (
    attacking["goals"] + attacking["assists"]
)

attacking["goals_per_game"] = (
    attacking["goals"] / attacking["games_played"]
).round(2)

attacking["assists_per_game"] = (
    attacking["assists"] / attacking["games_played"]
).round(2)

attacking["contributions_per_game"] = (
    attacking["goal_contributions"] /
    attacking["games_played"]
).round(2)


# GOALKEEPER METRICS

if (goalkeepers["clean_sheets"] > goalkeepers["games_played"]).any():
    raise ValueError("Clean sheets exceed reported appearances")

goalkeepers["clean_sheet_percentage"] = (
    goalkeepers["clean_sheets"] /
    goalkeepers["games_played"] * 100
).round(2)


# PLAYER DISCIPLINE METRICS

player_discipline["total_cards"] = (
    player_discipline["yellow_cards"] +
    player_discipline["red_cards"]
)


# TEAM DISCIPLINE METRICS

team_discipline["total_cards"] = (
    team_discipline["yellow_cards"] +
    team_discipline["red_cards"]
)

team_discipline["cards_per_game"] = (
    team_discipline["total_cards"] /
    team_discipline["games_played"]
).round(2)


# DIVISION REPORTING METRICS

if (reporting["team_goals_standings"] <= 0).any():
    raise ValueError("Invalid team goal totals")

reporting["goal_reporting_gap"] = (
    reporting["team_goals_standings"] -
    reporting["player_goals_recorded"]
)

reporting["goal_reporting_coverage"] = (
    reporting["player_goals_recorded"] /
    reporting["team_goals_standings"] * 100
).round(2)

reporting["goal_discrepancy_percentage"] = (
    reporting["goal_reporting_gap"] /
    reporting["team_goals_standings"] * 100
).round(2)


# EXPORT PROCESSED DATASETS

outputs = {
    "player_attacking_clean.csv": attacking,
    "goalkeeper_stats_clean.csv": goalkeepers,
    "player_discipline_clean.csv": player_discipline,
    "team_discipline_clean.csv": team_discipline,
    "division_reporting_clean.csv": reporting
}

print("\nEXPORTING PROCESSED DATASETS")
print("=" * 55)

for filename, df in outputs.items():
    df.to_csv(PROCESSED_DIR / filename, index=False)
    print(f"[SAVED] {filename}: {len(df)} records")


# DISPLAY ANALYTICAL RESULTS

print("\nTOP REPORTED GOAL CONTRIBUTORS")
print("=" * 55)

print(
    attacking.sort_values(
        "goal_contributions", ascending=False
    )[[
        "player_name",
        "team",
        "goals",
        "assists",
        "goal_contributions"
    ]].head(10).to_string(index=False)
)

print("\nDIVISION REPORTING COVERAGE")
print("=" * 55)

print(
    reporting[[
        "division",
        "player_goals_recorded",
        "team_goals_standings",
        "goal_reporting_gap",
        "goal_reporting_coverage"
    ]].to_string(index=False)
)

print("\nTotal records processed:", sum(
    len(df) for df in outputs.values()
))

print("\nPlayer statistics processing completed successfully.")
