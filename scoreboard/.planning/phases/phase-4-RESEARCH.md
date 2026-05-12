# Phase 4 Research: Live Support & API Access

## Objective
Extend the `gc-ingester` to handle live games and provide programmatic access to data via JSON API endpoints.

## 1. Live Game Support

### Observed Behaviors (based on GC web platform)
- **Status Codes**: Likely includes `live`, `streaming`, or `in_progress`.
- **Interception**: Live games trigger frequent API calls to:
    - `/stats`: Updates current score and player stats.
    - `/plays` or `/events`: Captures the latest play-by-play data.
- **Strategy**: 
    - Our current `interceptor.py` uses `networkidle` and a 5-second sleep. This is sufficient for a "snapshot" of a live game.
    - To provide "real-time" updates, we would need a `watch` mode that keeps the browser open and continues to save new JSON responses.
    - For now, we will focus on ensuring the `capture` command correctly identifies and saves live data when run manually.

### Tasks
- [ ] Update `discovery.py` to highlight live games in the CLI output (e.g., using a blinking or bold red style).
- [ ] Ensure `interceptor.py` can handle potential mid-game data structure variations (usually they are consistent).

## 2. API Access for Stats

### Objective
Expose the ingested data as JSON via FastAPI so other applications can consume it.

### Proposed Endpoints
- `GET /api/teams`: List all teams.
- `GET /api/teams/{team_id}/schedule`: Get the latest schedule for a team.
- `GET /api/games/{game_id}`: Get the full data for a specific game (latest snapshot).

### Implementation
- Modify `src/gc_ingester/web/app.py` to add these routes.
- Use `DataLoader` to fetch the data.
- Ensure the responses are clean JSON.

## 3. UI Improvements for Live Data
- Add a "Live" indicator to the dashboard for games with `live` status.
- Add an "API" button/link to game and team pages to show the JSON endpoint.
