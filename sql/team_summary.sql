DROP VIEW IF EXISTS team_season_summary;

CREATE VIEW team_season_summary AS

SELECT
    season,
    team,
    team_division,

    COUNT(*) AS played,

    SUM(CASE WHEN result = 'Win' THEN 1 ELSE 0 END) AS wins,
    SUM(CASE WHEN result = 'Draw' THEN 1 ELSE 0 END) AS draws,
    SUM(CASE WHEN result = 'Loss' THEN 1 ELSE 0 END) AS losses,

    SUM(goals_for) AS goals_for,
    SUM(goals_against) AS goals_against,
    SUM(goal_difference) AS goal_difference,
    SUM(points) AS points,

    ROUND(
        100.0 * SUM(CASE WHEN result = 'Win' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS win_percentage,

    ROUND(AVG(points), 2) AS points_per_game,
    ROUND(AVG(goals_for), 2) AS goals_per_game,
    ROUND(AVG(goals_against), 2) AS goals_conceded_per_game,

    SUM(CASE WHEN goals_against = 0 THEN 1 ELSE 0 END)
        AS clean_sheets,

    SUM(CASE WHEN goals_for = 0 THEN 1 ELSE 0 END)
        AS failed_to_score,

    SUM(CASE WHEN venue_type = 'Home' THEN points ELSE 0 END)
        AS home_points,

    SUM(CASE WHEN venue_type = 'Away' THEN points ELSE 0 END)
        AS away_points,

    SUM(CASE WHEN match_type = 'Intra-Divisional' THEN points ELSE 0 END)
        AS intra_divisional_points,

    SUM(CASE WHEN match_type = 'Cross-Divisional' THEN points ELSE 0 END)
        AS cross_divisional_points

FROM team_match_performance

GROUP BY season, team, team_division;
