# Developer Guide: GameChanger Ingester Architecture

This document provides a technical overview of how `gc-ingester` works.

## Architecture Diagram

```mermaid
graph TD
    CLI[CLI / Typer] --> Interceptor[Interceptor / Playwright]
    Interceptor --> Storage[Storage / Utils]
    Storage --> RawFiles[(Raw JSON Files)]
    Dashboard[Dashboard / FastAPI] --> DataLoader[DataLoader]
    DataLoader --> RawFiles
    DataLoader --> Transformer[Parsers / Transformer]
    Transformer --> Models[Models / Pydantic]
```

## Core Components

### 1. Interceptor (`src/gc_ingester/interceptor.py`)
The interceptor is the "heart" of the data acquisition process. Instead of making direct API calls (which are protected by complex signatures), it:
- Launches a Playwright browser.
- Navigates to a GameChanger URL.
- Listens for `response` events.
- Filters for JSON responses from GameChanger's API domains.
- Saves the raw JSON payloads to disk.

### 2. Models (`src/gc_ingester/models/`)
We use Pydantic (V2) for data modeling.
- `GCBaseModel`: A base class that configures Pydantic to ignore extra fields and allow population by alias (GameChanger uses `camelCase`, while we prefer `snake_case`).
- `Game`, `Team`, `Event`: Strongly typed models representing the domain entities.

### 3. Parsers (`src/gc_ingester/parsers/`)
The `Transformer` classes are responsible for validating and converting raw JSON data into our internal `Models`. This layer acts as a buffer against changes in GameChanger's API structure.

### 4. Data Loader (`src/gc_ingester/web/data_loader.py`)
The `DataLoader` handles the complexity of the filesystem-based storage. It:
- Locates the "latest" version of a JSON file for a given entity.
- Handles team listing and schedule aggregation.
- Provides a clean API for the FastAPI app.

## Data Storage
Data is stored in `data/raw/` with the following structure:
```text
data/raw/
├── discovery/
│   └── schedule/
│       └── [timestamp].json
├── games/
│   └── [game_id]/
│       └── [timestamp].json
└── teams/
    └── [team_id]/
        └── [timestamp].json
```

## Why Playwright Interception?
GameChanger uses a proprietary signing mechanism (`gc-signature`) for their API requests. Reverse-engineering this is brittle and difficult to maintain. By using Playwright, we let the browser handle the authentication and signing, and we simply "listen in" on the conversation.
