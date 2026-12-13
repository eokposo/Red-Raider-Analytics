DROP VIEW IF EXISTS team_match_performance;

CREATE VIEW team_match_performance AS

SELECT
    match_id,
    date,
    season,
    home_team AS team,
    home_division AS team_division,
    away_team AS opponent,
    away_division AS opponent_division,
    'Home' AS venue_type,
    home_goals AS goals_for,
    away_goals AS goals_against,
    home_goals - away_goals AS goal_difference,

    CASE
        WHEN home_goals > away_goals THEN 'Win'
        WHEN home_goals = away_goals THEN 'Draw'
        ELSE 'Loss'
    END AS result,

    home_points AS points,
    match_type,
    division AS fixture_division

FROM matches

UNION ALL

SELECT
    match_id,
    date,
    season,
    away_team AS team,
    away_division AS team_division,
    home_team AS opponent,
    home_division AS opponent_division,
    'Away' AS venue_type,
    away_goals AS goals_for,
    home_goals AS goals_against,
    away_goals - home_goals AS goal_difference,

    CASE
        WHEN away_goals > home_goals THEN 'Win'
        WHEN away_goals = home_goals THEN 'Draw'
        ELSE 'Loss'
    END AS result,

    away_points AS points,
    match_type,
    division AS fixture_division

FROM matches;
