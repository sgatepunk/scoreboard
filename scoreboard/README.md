# GameChanger Ingester

A Python-based tool to ingest, parse, and visualize softball game data from GameChanger (web.gc.com).

## Features
- **Team Discovery**: Automatically find all game IDs for a given team URL.
- **Data Ingestion**: Capture raw JSON data from GameChanger's internal APIs using Playwright.
- **Resilient Capture**: Automatic retries and error handling for transient network issues.
- **Batch Processing**: Capture data for an entire team's schedule in one command.
- **Data Parsing**: Convert raw JSON into structured models (Pydantic) and export to CSV or JSON.
- **Web Dashboard**: A lightweight FastAPI-based interface to browse your captured data.

## Installation

### 1. Install the package
```bash
pip install .
```

### 2. Setup Playwright
```bash
gc-ingest setup
```

## Usage

### Discover Games for a Team
```bash
gc-ingest discover https://web.gc.com/teams/[TEAM_ID]
```

### Batch Capture All Games
```bash
gc-ingest discover https://web.gc.com/teams/[TEAM_ID] --capture-all
```

### Capture a Single Game
```bash
gc-ingest capture https://web.gc.com/games/[GAME_ID]
```

### Launch the Dashboard
```bash
gc-ingest serve
```
Then visit `http://localhost:8000` in your browser.

### Parse and Export Data
```bash
gc-ingest parse data/raw/games/[GAME_ID]/[TIMESTAMP].json --format csv
```

## Project Structure
- `src/gc_ingester/`: Core application logic.
  - `discovery.py`: Team-level game discovery.
  - `interceptor.py`: Browser automation and data capture.
  - `models/`: Pydantic models for structured data.
  - `parsers/`: Logic for converting raw JSON to models.
  - `web/`: FastAPI dashboard and templates.
- `data/raw/`: Local storage for ingested JSON files.

## License
MIT
