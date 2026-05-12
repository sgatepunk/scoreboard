# Feature Landscape: GameChanger Data Ingestion

**Domain:** Sports Data / Softball
**Researched:** 2024-05-06

## Table Stakes

Features users expect for a data ingestion tool.

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Team Roster Sync | Need player names and numbers. | Low | Available via `/teams/{team_id}/player` endpoint. |
| Season Stats (CSV) | Primary source for cumulative totals. | Low | Official export available to staff. |
| Game Schedule | Necessary to know when to start scraping. | Low | Available via `/teams/{team_id}/schedule` endpoint. |
| Box Score Ingestion | Provides final results and pitch counts. | Medium | Requires PDF parsing or API interception. |

## Differentiators

Features that set this project apart.

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| Live Play-by-Play | Real-time scoreboard updates. | High | Requires interception of the `/events` stream. |
| Ball-in-Play Mapping | Visualizing hit locations. | High | Data contains (x, y) coordinates for hits. |
| Shot Clock / Inning Logic | Predicting game duration. | Medium | Derived from event timestamps. |

## Anti-Features

Features to explicitly NOT build.

| Anti-Feature | Why Avoid | What to Do Instead |
|--------------|-----------|-------------------|
| Direct API Auth | Too complex (reverse engineering `gc-signature`). | Intercept network traffic in an automated browser. |
| Large-scale scraping | Risk of IP bans and account suspension. | Focus on targeted ingestion for specific teams. |

## Feature Dependencies

```
Team ID → Schedule → Event Stream → Live Scoreboard
Team ID → Roster → Stats Mapping
```

## MVP Recommendation

Prioritize:
1. **Official CSV Ingestion:** Reliable baseline for stats.
2. **Team Roster Sync:** Basic identification.
3. **Game Result Sync:** Fetching final scores from schedule endpoint.

Defer: **Live Play-by-Play Stream** until Phase 2, as it requires significantly more complex infrastructure (Playwright/Socket interception).

## Sources

- [r/GameChangerApp community discussions](https://reddit.com/r/GameChangerApp)
- [Dugout app feature list](https://getdugout.com)
