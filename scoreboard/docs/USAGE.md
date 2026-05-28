# User Guide: GameChanger Ingester

This guide provides detailed instructions on how to use `gc-ingester` to capture and visualize softball game data.

## 1. Getting Started

### Installation
Install the package and setup the browser binaries:
```bash
pip install .
gc-ingest setup
```

## 2. Capturing Data

### Finding IDs
`gc-ingester` relies on URLs and IDs from the GameChanger website (`web.gc.com`).

- **Team ID**: Navigate to a team's home page. The ID is the long string in the URL (e.g., `https://web.gc.com/teams/abcdef12345`).
- **Game ID**: Navigate to a specific game's page. The ID is in the URL (e.g., `https://web.gc.com/games/xyz789`).

### Discovery
Discovery finds all games for a team and saves their basic info.
```bash
gc-ingest discover https://web.gc.com/teams/[TEAM_ID]
```
Use `--capture-all` to automatically trigger a full data capture for every game found in the schedule.

### Single Game Capture
Capture full stats and play-by-play for a single game:
```bash
gc-ingest capture https://web.gc.com/games/[GAME_ID]
```

## 3. Visualizing Data

### The Dashboard
Launch the web dashboard to browse your captured data:
```bash
gc-ingest serve
```
Open `http://localhost:8000` in your browser.

- **Index Page**: Lists all discovered teams.
- **Team Page**: Shows the team's schedule and the capture status of each game.
- **Game Page**: Shows detailed stats (if captured).
- **LIVE Badge**: Games currently in progress are highlighted with a pulsing red "LIVE" badge.

## 4. Exporting Data
You can export captured data to CSV for use in Excel or other tools.
```bash
gc-ingest parse data/raw/games/[GAME_ID]/[TIMESTAMP].json --format csv
```

## 5. Troubleshooting

### Playwright Errors
If you see errors about "browser not installed", run:
```bash
gc-ingest setup
```

### Missing Data
The interceptor captures data by watching network traffic. If a page fails to load or GameChanger changes their API structure, capture might fail.
- Check the console output for "Captured: ..." messages.
- If data is missing, try running the command again. The tool includes built-in retries.

### Headless Mode
By default, the tool runs a "headless" browser (invisible). To see what the browser is doing (for debugging), use the `--no-headless` flag:
```bash
gc-ingest capture [URL] --no-headless
```
