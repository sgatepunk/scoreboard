# GameChanger Ingester: Operation Manual

This guide provides step-by-step instructions for the core features of the `gc-ingester` tool.

---

## 1. How to Ingest a Single Game
Use this when you have a specific GameChanger game URL or ID (e.g., `https://web.gc.com/games/XXXXX`).

**Command:**
```bash
poetry run gc-ingest game <GAME_ID_OR_URL>
```

**Example:**
```bash
poetry run gc-ingest game https://web.gc.com/games/5f4e...
```
*   **What happens:** A headless browser opens, intercepts the game data, and saves the raw JSON to `data/raw/games/<GAME_ID>.json`.

---

## 2. How to Discover & Ingest All Games for a Team
Use this to automatically find and ingest every game listed on a team's schedule page.

**Step A: Discovery**
Find all games for a team:
```bash
poetry run gc-ingest discovery <TEAM_URL>
```

**Step B: Batch Ingestion**
Once discovered, you can ingest all games found:
```bash
poetry run gc-ingest discovery <TEAM_URL> --ingest
```
*   **What happens:** The tool first scrapes the schedule for all game IDs, then sequentially visits each game page to capture its data.

---

## 3. How to Export Ingested Data
After data is captured, you can export it into structured JSON or CSV formats for analysis.

**Export to CSV:**
```bash
poetry run gc-ingest export <GAME_ID> --format csv
```

**Export to Structured JSON:**
```bash
poetry run gc-ingest export <GAME_ID> --format json
```
*   **Output Location:** Files are saved in the `dist/` directory by default.

---

## 4. How to Use the Web Dashboard
Visualize your ingested data in a user-friendly web interface.

**Launch the Dashboard:**
```bash
poetry run gc-ingest dashboard
```

**Usage:**
1.  Open your browser to `http://127.0.0.1:8000`.
2.  **Home Page**: View a list of all discovered teams.
3.  **Team View**: See the schedule and status (captured/pending) for a specific team.
4.  **Game View**: Drill down into the details of a specific captured game.

---

## 5. Summary of Commands
| Action | Command |
| :--- | :--- |
| **Ingest Game** | `poetry run gc-ingest game <ID>` |
| **Discover Team** | `poetry run gc-ingest discovery <URL>` |
| **Ingest Team** | `poetry run gc-ingest discovery <URL> --ingest` |
| **Export Data** | `poetry run gc-ingest export <ID> --format <csv\|json>` |
| **Dashboard** | `poetry run gc-ingest dashboard` |
| **Help** | `poetry run gc-ingest --help` |
