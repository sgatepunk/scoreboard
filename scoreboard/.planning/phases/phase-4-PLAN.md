# Plan: Phase 4 - Live Support & API Access

## Objective
Support live game identification and provide JSON API endpoints for programmatic data access.

## Implementation Steps

### 1. Update Discovery Logic (`src/gc_ingester/discovery.py`)
- Enhance the `status` parsing to be more inclusive of live states (e.g., `live`, `in_progress`).

### 2. Implement API Endpoints (`src/gc_ingester/web/app.py`)
- Add a new group of routes under `/api`.
- `/api/teams`: Returns list of teams.
- `/api/teams/{team_id}/schedule`: Returns the latest discovery JSON for that team.
- `/api/games/{game_id}`: Returns the latest captured JSON for that game.

### 3. Enhance Web Dashboard UI
- **Live Indicator**: Update `team.html` to highlight games with "live" status using a red badge.
- **API Links**: Add "Raw JSON API" links to the Team and Game detail pages for easier debugging/integration.

### 4. Verification
- Use `curl` to verify the new `/api` endpoints return valid JSON.
- Manually check the dashboard for the new "Live" indicators and API links.

## Verification & Testing
- `curl http://localhost:8000/api/teams`
- `curl http://localhost:8000/api/games/{game_id}`
- Verify that live statuses are correctly rendered in the HTML.
