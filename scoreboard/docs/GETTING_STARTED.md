# Getting Started: GameChanger Ingester

Follow these four steps to set up, run, and use the GameChanger Ingester.

---

## 1. Setup of the Application

### Prerequisites
- **Python 3.10 or higher**
- **Poetry** (recommended for dependency management)

### Installation Steps
1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd scoreboard
   ```

2. **Install dependencies**:
   ```bash
   poetry install
   ```

3. **Install Playwright Browsers**:
   The application uses Playwright to capture data. You must install the required browser binaries:
   ```bash
   poetry run playwright install chromium
   ```

---

## 2. Running the Application

The application is controlled via the `gc-ingest` CLI tool. You can run it using `poetry run`:

### Check if it works
```bash
poetry run gc-ingest --help
```

### Core Commands
- `game`: Ingest data for a single game.
- `discovery`: Find all games for a team and optionally ingest them.
- `export`: Convert captured data to CSV or JSON.
- `dashboard`: Launch the web interface.

---

## 3. Setting Up a Game to Ingest

To ingest a game, you need its **Game ID** or its **public URL** from `web.gc.com`.

### Finding the Game ID
1. Go to [web.gc.com](https://web.gc.com) and find the game you want.
2. The URL will look like: `https://web.gc.com/games/5f4e3d2c1b0a...`
3. The string of characters after `/games/` is your **Game ID**.

### Running the Ingestion
Execute the following command to start the capture:
```bash
# Using the full URL
poetry run gc-ingest game https://web.gc.com/games/<GAME_ID>

# OR using just the ID
poetry run gc-ingest game <GAME_ID>
```
*Tip: If the game is private, make sure you are logged into GameChanger in your default browser, or the tool will only capture public data.*

---

## 4. How to Access Ingested Data

There are three ways to access your data after ingestion:

### A. Raw Data (The "Database")
All captured data is stored as raw JSON files in the `data/` directory:
- `data/raw/games/<GAME_ID>.json`: Contains full play-by-play and box score data.
- `data/raw/discovery/`: Contains team schedule information.

### B. Exported Data (CSV/JSON)
If you prefer to work with Excel or specialized tools, export the data:
```bash
poetry run gc-ingest export <GAME_ID> --format csv
```
Your files will appear in the `dist/` directory.

### C. Web Dashboard & API
The easiest way to browse data is via the built-in dashboard:
```bash
poetry run gc-ingest dashboard
```
Open [http://localhost:8000](http://localhost:8000) in your browser.
- **Web UI**: Navigate teams and games visually.
- **API**: Access structured data at `http://localhost:8000/api/games/<GAME_ID>`.
