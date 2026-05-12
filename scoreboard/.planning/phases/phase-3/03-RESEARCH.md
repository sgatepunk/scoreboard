# Phase 3-03 Research: Web Dashboard

## Objective
Provide a read-only web interface to visualize the ingested GameChanger data (Teams, Games, and Stats).

## Tech Stack
- **Backend**: FastAPI (Python)
- **Frontend**: Jinja2 Templates + Tailwind CSS (via CDN)
- **Data Source**: The `data/raw` directory (Local Filesystem)

## Architecture

### 1. Data Loader
- A utility to scan `data/raw` and aggregate the latest snapshots for:
    - **Discovery**: Team schedules and game IDs.
    - **Games**: Specific game stats and box scores.
    - **Teams**: Roster information.

### 2. API / Routes
- `GET /`: Overview page. Lists all teams discovered in `data/raw/discovery`.
- `GET /team/{team_id}`: Team page. Shows the schedule (from discovery) and roster (if captured).
- `GET /game/{game_id}`: Game details. Shows the score, plays, and stats (if captured).

### 3. UI Design
- **Simple & Clean**: Use Tailwind for rapid styling.
- **Card-based layout**: For games and players.
- **Interactive**: Links between teams and games.

## Implementation Details

### Dependencies
- `fastapi`
- `uvicorn`
- `jinja2`

### File Structure
- `src/gc_ingester/web/`: Web application code.
- `src/gc_ingester/web/templates/`: Jinja2 templates.
- `src/gc_ingester/web/main.py`: FastAPI application entry point.

## Challenges
- **Data Aggregation**: Efficiently finding the "latest" file in a timestamped directory structure.
- **No Database**: Since there's no DB yet, we'll rely on FS scanning. This is fine for a small local tool but might need an index if the data grows large.

## Next Steps
- [ ] Add `fastapi`, `uvicorn`, and `jinja2` to `pyproject.toml`.
- [ ] Implement the `DataLoader` utility.
- [ ] Create the FastAPI app and routes.
- [ ] Design the basic Jinja2 templates.
