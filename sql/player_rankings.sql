DROP VIEW IF EXISTS player_performance_rankings;

CREATE VIEW player_performance_rankings AS

SELECT
    season,
    division,
    player_name,
    team,
    games_played,
    goals,
    assists,
    goal_contributions,
    goals_per_game,
    assists_per_game,
    contributions_per_game,

    RANK() OVER (
        PARTITION BY season, division
        ORDER BY goals DESC
    ) AS goals_rank,

    RANK() OVER (
        PARTITION BY season, division
        ORDER BY assists DESC
    ) AS assists_rank,

    RANK() OVER (
        PARTITION BY season, division
        ORDER BY goal_contributions DESC
    ) AS contributions_rank,

    RANK() OVER (
        PARTITION BY season, division
        ORDER BY contributions_per_game DESC
    ) AS efficiency_rank

FROM player_attacking;