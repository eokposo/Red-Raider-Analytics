# Data Sources and Quality

## Primary Data Source

USCCS Fall 2026 Regular Season
https://www.collegeclubsoccer.com/2026-regular-season

Collection date: December 9, 2026
Collection method: Manual extraction
Raw records: 36 matches
Core divisional matches: 28
Additional fixtures: 8

## Competition Rules

https://www.collegeclubsoccer.com/promotion-relegation

- Win: 3 points
- Draw: 1 point
- Loss: 0 points
- Cross-divisional fixtures contribute to standings
  according to firsthand participant knowledge.
- Red River Men uses a two-team promotion and
  relegation system.
- Fall 2026 results determine Fall 2027 divisions.

## Known Data Quality Issues

### DQ001 - Inconsistent Match Status

Match ID: M030
Fixture: Abilene Christian vs Texas Tech
Date: November 7, 2026
Result: 3-4

The aggregated schedule reports the match as Final,
while the underlying match page reports In Progress.

Published Texas Tech points: 8
Calculated points including this fixture: 11

The status discrepancy may explain the difference.

### DQ002 - Goal Difference Calculation

North Texas has 28 published goals scored and
3 goals conceded, but an official goal difference
of +22 instead of the calculated +25.

The source states that official goal difference
follows SportsEngine standings settings.

## Data Handling Decisions

- Preserve all raw match records.
- Store transformed data separately.
- Retain source URLs for traceability.
- Distinguish official and calculated standings.
- Do not exclude cross-divisional points automatically.
- Verify unresolved competition rules before making
  definitive promotion or relegation predictions.
