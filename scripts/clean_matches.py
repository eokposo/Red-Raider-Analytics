import pandas as pd
from pathlib import Path

# Define project paths
ROOT = Path(__file__).resolve().parent.parent

RAW_FILE = ROOT / "data" / "raw" / "matches.csv"
STANDINGS_FILE = ROOT / "data" / "raw" / "official_standings.csv"
OUTPUT_DIR = ROOT / "data" / "processed"

# Load datasets
df = pd.read_csv(RAW_FILE)
standings = pd.read_csv(STANDINGS_FILE)

print("RED RAIDER ANALYTICS - DATA CLEANING")
print("=" * 45)

# Clean text fields
text_columns = df.select_dtypes(include=["object", "string"]).columns

for column in text_columns:
    df[column] = df[column].str.strip()

# Validate required fields
required_columns = [
    "match_id", "date", "season",
    "home_team", "away_team", "division", "status"
]

if df[required_columns].isnull().any().any():
    raise ValueError("Missing required match information")

# Validate match identifiers
if df["match_id"].duplicated().any():
    raise ValueError("Duplicate match IDs detected")

# Validate duplicate fixtures
if df.duplicated([
    "season", "date", "home_team", "away_team"
]).any():
    raise ValueError("Duplicate fixtures detected")

# Validate dates
df["date"] = pd.to_datetime(
    df["date"], errors="raise"
).dt.strftime("%Y-%m-%d")

# Prevent teams from playing themselves
if (df["home_team"] == df["away_team"]).any():
    raise ValueError("Invalid self-match detected")

# Map teams to their official divisions
team_divisions = standings.set_index(
    ["season", "team"]
)["division"].to_dict()

df["home_division"] = [
    team_divisions.get((season, team))
    for season, team in zip(df["season"], df["home_team"])
]

df["away_division"] = [
    team_divisions.get((season, team))
    for season, team in zip(df["season"], df["away_team"])
]

if df[["home_division", "away_division"]].isnull().any().any():
    raise ValueError("Unrecognized team detected")

# Classify fixtures
df["match_type"] = "Cross-Divisional"

same_division = df["home_division"] == df["away_division"]

df.loc[same_division, "match_type"] = "Intra-Divisional"

# Record data source
df["source_url"] = (
    "https://www.collegeclubsoccer.com/2026-regular-season"
)

# Separate completed and incomplete fixtures
completed = df[df["status"] == "Final"].copy()
incomplete = df[df["status"] != "Final"].copy()

# Validate completed match scores
for column in ["home_goals", "away_goals"]:

    completed[column] = pd.to_numeric(
        completed[column], errors="raise"
    )

    if completed[column].isnull().any():
        raise ValueError("Completed match has missing scores")

    if (completed[column] < 0).any():
        raise ValueError("Negative score detected")

    if (completed[column] % 1 != 0).any():
        raise ValueError("Non-integer score detected")

    completed[column] = completed[column].astype(int)

# Calculate match metrics
completed["total_goals"] = (
    completed["home_goals"] + completed["away_goals"]
)

completed["goal_difference"] = (
    completed["home_goals"] - completed["away_goals"]
)

completed["result"] = "Draw"

completed.loc[
    completed["goal_difference"] > 0, "result"
] = "Home Win"

completed.loc[
    completed["goal_difference"] < 0, "result"
] = "Away Win"

# Calculate points
completed["home_points"] = completed["result"].map({
    "Home Win": 3,
    "Draw": 1,
    "Away Win": 0
})

completed["away_points"] = completed["result"].map({
    "Home Win": 0,
    "Draw": 1,
    "Away Win": 3
})

# Export processed datasets
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

completed = completed.sort_values(["date", "match_id"])

completed.to_csv(
    OUTPUT_DIR / "matches_clean.csv",
    index=False
)

incomplete.to_csv(
    OUTPUT_DIR / "incomplete_fixtures.csv",
    index=False
)

# Display validation results
print(f"Total fixtures: {len(df)}")
print(f"Completed fixtures: {len(completed)}")
print(f"Incomplete fixtures: {len(incomplete)}")
print(f"Registered teams: {standings['team'].nunique()}")
print(f"Divisions: {standings['division'].nunique()}")

print("\nFixture classification:")
print(df["match_type"].value_counts().to_string())

print("\nCompleted match outcomes:")
print(completed["result"].value_counts().to_string())

print(f"\nTotal goals: {completed['total_goals'].sum()}")
print(f"Average goals: {completed['total_goals'].mean():.2f}")

print("\nIncomplete fixtures:")
print(incomplete[[
    "date", "home_team", "away_team", "status"
]].to_string(index=False))

print("\nData cleaning completed successfully.")
