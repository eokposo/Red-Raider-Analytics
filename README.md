# Red Raider Analytics

### Turning College Soccer Data into Actionable Performance Insights

An end-to-end sports analytics project analyzing the Fall 2026
United States Collegiate Club Soccer (USCCS) Red River and
Red River II divisions using Python, SQL and Power BI.

**Version:** 1.0 — Minimum Viable Product (MVP)

**Developed by:** Ewomazino Okposo

## Project Overview

As a member of the Texas Tech Men's Club Soccer team, I
experienced firsthand the challenges of evaluating team
performance without a centralized analytics system.

After Texas Tech finished fifth in the Red River division
and missed national qualification, I identified an opportunity
to leverage data analytics to better understand team
performance, benchmark competitors and support future
coaching decisions.

Red Raider Analytics transforms publicly reported soccer
statistics into an interactive business intelligence solution.

## Project Scope

| Metric | Coverage |
|---|---:|
| Season | Fall 2026 |
| Divisions | 2 |
| Teams | 16 |
| Completed Matches | 63 |
| Postponed Fixtures | 1 |
| Total Goals | 255 |
| Average Goals per Match | 4.05 |
| Player Attacking Records | 54 |
| Automated Validation Checks | 29 |
| Interactive Dashboard Pages | 3 |

## Project Objectives

- Centralize fragmented league and player statistics.
- Build a structured and reusable data processing pipeline.
- Evaluate attacking and defensive team performance.
- Identify leading players across both divisions.
- Enable interactive comparisons between competing teams.
- Investigate discrepancies in published statistics.
- Support data-driven coaching and performance decisions.

## Technology Stack

| Technology | Application |
|---|---|
| Python | Data processing and automation |
| Pandas | Data cleaning and transformation |
| SQL | Analytical queries and rankings |
| SQLite | Relational database management |
| Power BI | Interactive dashboards |
| DAX | Dynamic measures and calculations |
| Power Query | Data preparation and integration |
| VS Code | Development environment |
| GitHub | Version control and documentation |

## Data Architecture

```mermaid
flowchart TD
    A[Public USCCS Data] --> B[Raw CSV Files]
    B --> C[Python and Pandas]
    C --> D[Data Cleaning and Validation]
    D --> E[Processed CSV Files]
    E --> F[SQLite Database]
    F --> G[SQL Analytical Views]
    G --> H[Analytical CSV Exports]
    H --> I[Power BI Data Model]
    E --> I
    I --> J[Interactive Dashboards]
    J --> K[Performance Insights]
```

## Dashboard Previews

### 1. League Overview

Provides a comprehensive overview of both divisions,
including league standings, calculated season statistics,
team rankings, attacking and defensive performance,
match outcomes and cross-divisional results.

Features include:

- Interactive division filtering.
- League-wide performance indicators.
- Official and calculated standings.
- Team performance benchmarking.
- Cross-divisional performance analysis.

![League Overview](dashboard/screenshots/league_overview.png)

### 2. Player Statistics

Evaluates individual player performance using published
attacking, goalkeeping and disciplinary statistics.

Features include:

- Dynamic player performance rankings.
- Goals and assists leaderboards.
- Golden Boot Race.
- Playmaker Race.
- Golden Glove Race.
- Player disciplinary records.
- Division-specific filtering.

![Player Statistics](dashboard/screenshots/player_statistics.png)

### 3. Team Comparison

Allows users to independently select and compare any two
teams across six performance indicators.

Comparison metrics include:

- Goals scored.
- Goals conceded.
- Wins.
- Losses.
- Calculated points.
- Win percentage.

![Team Comparison](dashboard/screenshots/team_comparison.png)

## Key Analytical Findings

### Cross-Divisional Performance

Red River teams won all eight completed cross-divisional
matches, scoring 41 goals and conceding 11.

This highlights a substantial performance difference
between the two divisions during the observed season.

### Texas Tech Performance

Across eight completed regular-season matches, including
cross-divisional fixtures, Texas Tech recorded:

| Metric | Result |
|---|---:|
| Matches Played | 8 |
| Wins | 3 |
| Draws | 2 |
| Losses | 3 |
| Goals Scored | 15 |
| Goals Conceded | 19 |
| Goal Difference | -4 |
| Calculated Points | 11 |
| Win Percentage | 37.5% |

### Competitive Benchmarking

North Texas recorded 40 goals scored, five goals conceded
and a 75% win rate across eight completed matches.

Comparing Texas Tech against North Texas highlights
opportunities to improve attacking output, defensive
consistency and overall competitive performance.

### Player Performance

Among the collected published player records:

- Sebastian Coronado led the Golden Boot Race with eight goals.
- Ewomazino Okposo led the Playmaker Race with four assists.
- Three goalkeepers shared the highest reported clean-sheet
  total of two.

### Data Reporting Discrepancies

The published player goal totals accounted for approximately
84.7% of the combined goals reported in the official
division standings.

This aggregate comparison highlights the need for more
consistent reporting and further investigation into
differences in reporting coverage and scope.

## Data Engineering and Validation

The data processing pipeline includes:

- Raw data preservation.
- Duplicate detection.
- Missing-value validation.
- Team and division mapping.
- Match status classification.
- Numerical data validation.
- Automated performance metric calculations.
- SQL-based player rankings.
- Official standings reconciliation.
- Analytical CSV exports.

A total of 29 automated validation checks passed across
the match and player data pipelines.

These checks establish internal data consistency but do
not independently verify the accuracy of source statistics.

## Data Sources and Limitations

Primary source:

[United States Collegiate Club Soccer](https://www.collegeclubsoccer.com/2026-regular-season)

Data was manually collected from publicly available league
schedules, results, standings and player statistics.

Important limitations:

- Player statistics depend on published team reporting.
- Reporting completeness may vary across teams.
- Published leaderboards may not include every player.
- Official standings and calculated season totals may differ.
- Calculated team statistics include completed
  cross-divisional fixtures.
- Postponed fixtures are excluded from performance calculations.
- Detailed event data such as shots, possession, expected
  goals and player minutes was unavailable.

Official and calculated statistics are preserved separately
to maintain transparency.

## Repository Structure

```text
Red-Raider-Analytics/
├── dashboard/
│   └── screenshots/
├── data/
│   ├── raw/
│   └── processed/
├── docs/
│   └── data_sources.md
├── scripts/
├── sql/
├── .gitignore
├── README.md
└── requirements.txt
```

## Getting Started

### Prerequisites

- Python
- Power BI Desktop
- Git (optional)

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Data Pipeline

From the project root, execute:

```bash
python scripts/clean_matches.py
python scripts/build_database.py
python scripts/run_analysis.py
python scripts/validate_data.py
python scripts/clean_player_stats.py
python scripts/load_player_stats.py
python scripts/run_player_analysis.py
python scripts/validate_player_stats.py
```

### Explore the Dashboard


Download the Power BI report from the dashboard directory
and open it using Power BI Desktop.

Use the division filters and independent team selectors
to explore the available statistics.

Dashboard screenshots are also provided for users without
Power BI Desktop.
[Download the Interactive Power BI Dashboard (.pbix)](dashboard/Red_Raider_Analytics.pbix)

## Future Development

Potential enhancements beyond the MVP include:

- Dedicated Texas Tech performance dashboard.
- Individual player comparison.
- Match-by-match performance trends.
- Home and away performance analysis.
- Standardized team statistics collection system.
- Multi-season performance tracking.
- Automated data ingestion.
- Public interactive dashboard deployment.
- Coaching reports and performance recommendations.

## Business Value

Red Raider Analytics demonstrates how fragmented sports
data can be transformed into structured, accessible and
decision-oriented business intelligence.

The project applies principles of data engineering,
business analysis, technology consulting and performance
analytics to a real-world competitive environment.

## Author

**Ewomazino Okposo**

Computer Science | Mathematics Minor

Texas Tech University — Class of 2027

Interests: Technology Consulting, Data Analytics,
Business Intelligence and Solutions Engineering.

---

Red Raider Analytics is an independent portfolio project
and is not an official product of Texas Tech University
or USCCS.