# Plan: Phase 3-03 - Web Dashboard

## Objective
Implement a lightweight web interface to browse and visualize ingested GameChanger data.

## Implementation Steps

### 1. Dependency Update
- Add `fastapi`, `uvicorn`, and `jinja2` to `pyproject.toml`.
- Run `poetry install` (simulated or instructions for user).

### 2. Data Access Layer (`src/gc_ingester/web/data_loader.py`)
- Implement a helper to find and load the latest JSON file for a given category/entity.
- Implement methods to list all discovered teams.
- Implement methods to get the schedule for a team and details for a game.

### 3. Web Server (`src/gc_ingester/web/app.py`)
- Initialize FastAPI app.
- Configure Jinja2 templates directory.
- Define routes:
    - `/`: Home (Team list).
    - `/team/{team_id}`: Team details (Schedule + Roster).
    - `/game/{game_id}`: Game details (Stats/Plays).

### 4. Templates (`src/gc_ingester/web/templates/`)
- `base.html`: Common layout with Tailwind CDN.
- `index.html`: Team listing.
- `team.html`: Game list for a team.
- `game.html`: Detailed game view.

### 5. CLI Integration (`src/gc_ingester/cli/main.py`)
- Add a new command `serve` to start the web server.
- Default to `localhost:8000`.

## Verification & Testing
- Start the server using `gc-ingest serve`.
- Navigate to `http://localhost:8000` and verify the UI.
- Ensure data from `data/raw` is correctly reflected in the UI.
