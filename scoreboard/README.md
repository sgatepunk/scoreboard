# GameChanger Ingester

A Python-based tool to ingest, parse, and visualize softball game data from GameChanger (web.gc.com).

## 🚀 Quick Start

### 1. Install
```bash
pip install .
gc-ingest setup
```

### 2. Discover & Capture
```bash
# Find games for a team and capture them all
gc-ingest discover https://web.gc.com/teams/[TEAM_ID] --capture-all
```

### 3. Serve
```bash
# Launch the dashboard
gc-ingest serve
```
Visit `http://localhost:8000` to see your data!

## 📖 Documentation
- **[User Guide](docs/USAGE.md)**: Detailed instructions on discovery, capture, and the dashboard.
- **[Developer Guide](docs/DEVELOPER.md)**: Technical overview of the architecture and data models.
- **[Contributing](CONTRIBUTING.md)**: Guidelines for setting up the dev environment and submitting changes.

## 🏗️ Architecture
```mermaid
graph TD
    CLI[CLI] --> Playwright[Playwright Interceptor]
    Playwright --> JSON[(Local JSON Storage)]
    JSON --> Parser[Pydantic Parsers]
    Parser --> Web[FastAPI Dashboard]
```

## Features
- **Team Discovery**: Automatically find all game IDs for a given team URL.
- **Data Ingestion**: Capture raw JSON data from GameChanger's internal APIs using Playwright.
- **Resilient Capture**: Automatic retries and error handling for transient network issues.
- **Batch Processing**: Capture data for an entire team's schedule in one command.
- **Data Parsing**: Convert raw JSON into structured models (Pydantic) and export to CSV or JSON.
- **Web Dashboard**: A lightweight FastAPI-based interface to browse your captured data.
- **JSON API**: Programmatic access to your ingested data via FastAPI endpoints.
