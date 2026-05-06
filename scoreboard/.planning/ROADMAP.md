# Roadmap: GameChanger Ingester

## Phase 1: Foundation & Interception (Current)
*Goal: Prove we can reliably get raw data from gc.com using Playwright.*

**Requirements:** [PH1-01, PH1-02, PH1-03, PH1-04]

**Plans:** 2 plans
- [ ] phase-1-01-PLAN.md — Environment setup and CLI scaffolding.
- [ ] phase-1-02-PLAN.md — Interception logic and data persistence.

- [ ] PH1-01: Scaffolding: Setup Python environment with Playwright.
- [ ] PH1-02: Browser Automation: Create a script that opens a game page.
- [ ] PH1-03: Network Interception: Capture the `events` or `stats` JSON from network traffic.
- [ ] PH1-04: Data Persistence: Save raw captured JSON to disk.

## Phase 2: Data Structuring & CLI
*Goal: Transform raw data into usable formats and provide a user-friendly way to run the tool.*
- [ ] Schema Mapping: Define internal models for Games, Teams, and Plays.
- [ ] Data Parser: Convert raw GC JSON to the internal models.
- [ ] CLI Implementation: Create `main.py` with arguments for `--game-id`, `--team-id`, and `--output`.
- [ ] Multi-format Export: Add support for CSV and structured JSON exports.

## Phase 3: Advanced Ingestion & Display
*Goal: Improve performance and add a light web interface.*
- [ ] Team-Level Discovery: Automatically find all game IDs for a given team.
- [ ] Web Dashboard (Optional): A simple FastAPI server to visualize the ingested data.
- [ ] Error Handling & Retries: Robust handling of network failures and site changes.
- [ ] Packaging: Make the tool installable via `pip` or `poetry`.
