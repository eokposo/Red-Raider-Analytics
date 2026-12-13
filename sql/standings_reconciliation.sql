DROP VIEW IF EXISTS standings_reconciliation;

CREATE VIEW standings_reconciliation AS

SELECT
    o.season,
    o.division,
    o.team,
    o.official_rank,

    o.played AS official_played,
    c.played AS calculated_played,
    c.played - o.played AS played_difference,

    o.points AS official_points,
    c.points AS calculated_points,
    c.points - o.points AS points_difference,

    c.intra_divisional_points,
    c.cross_divisional_points,

    o.goals_for AS official_goals_for,
    c.goals_for AS calculated_goals_for,
    c.goals_for - o.goals_for AS goals_for_difference,

    o.goals_against AS official_goals_against,
    c.goals_against AS calculated_goals_against,
    c.goals_against - o.goals_against
        AS goals_against_difference,

    o.goal_difference AS official_goal_difference,
    c.goal_difference AS calculated_goal_difference,

    o.goals_for - o.goals_against
        AS official_arithmetic_goal_difference,

    o.goal_difference - (o.goals_for - o.goals_against)
        AS official_gd_discrepancy,

    CASE
        WHEN c.team IS NULL
            THEN 'Missing Calculated Record'
        WHEN c.played = o.played
            AND c.points = o.points
            AND c.goals_for = o.goals_for
            AND c.goals_against = o.goals_against
            AND c.goal_difference = o.goal_difference
            THEN 'Match'
        ELSE 'Review Required'
    END AS reconciliation_status

FROM official_standings AS o

LEFT JOIN team_season_summary AS c
    ON o.team = c.team
    AND o.season = c.season
    AND o.division = c.team_division;
