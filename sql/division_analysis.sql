DROP VIEW IF EXISTS cross_divisional_summary;

CREATE VIEW cross_divisional_summary AS

SELECT
    season,
    team_division,
    COUNT(*) AS matches_played,

    SUM(CASE WHEN result = 'Win' THEN 1 ELSE 0 END) AS wins,
    SUM(CASE WHEN result = 'Draw' THEN 1 ELSE 0 END) AS draws,
    SUM(CASE WHEN result = 'Loss' THEN 1 ELSE 0 END) AS losses,

    SUM(goals_for) AS goals_for,
    SUM(goals_against) AS goals_against,
    SUM(goal_difference) AS goal_difference,
    SUM(points) AS total_points,

    ROUND(
        100.0 * SUM(CASE WHEN result = 'Win' THEN 1 ELSE 0 END)
        / COUNT(*), 2
    ) AS win_percentage,

    ROUND(AVG(goals_for), 2) AS goals_per_game,
    ROUND(AVG(goals_against), 2) AS goals_conceded_per_game

FROM team_match_performance

WHERE match_type = 'Cross-Divisional'

GROUP BY season, team_division;
