# Roadmap: GameChanger Ingester

## Phase 1: Foundation & Interception (Complete)
*Goal: Prove we can reliably get raw data from gc.com using Playwright.*

**Requirements:** [PH1-01, PH1-02, PH1-03, PH1-04]

**Plans:** 2 plans
- [x] phase-1-01-PLAN.md — Environment setup and CLI scaffolding.
- [x] phase-1-02-PLAN.md — Interception logic and data persistence.

- [x] PH1-01: Scaffolding: Setup Python environment with Playwright.
- [x] PH1-02: Browser Automation: Create a script that opens a game page.
- [x] PH1-03: Network Interception: Capture the `events` or `stats` JSON from network traffic.
- [x] PH1-04: Data Persistence: Save raw captured JSON to disk.

## Phase 2: Data Structuring & CLI (Complete)
*Goal: Transform raw data into usable formats and provide a user-friendly way to run the tool.*

**Requirements:** [PH2-01, PH2-02, PH2-03, PH2-04]

**Plans:** 2 plans
- [x] phase-2-01-PLAN.md — Data Models & Parser Logic.
- [x] phase-2-02-PLAN.md — CLI & Exporters.

- [x] PH2-01: Schema Mapping: Define internal models for Games, Teams, and Plays using Pydantic.
- [x] PH2-02: Data Parser: Convert raw GC JSON to the internal models.
- [x] PH2-03: CLI Implementation: Refactor to Typer and add subcommands.
- [x] PH2-04: Multi-format Export: Add support for CSV and structured JSON exports.

## Phase 3: Advanced Ingestion & Display (Complete)
*Goal: Improve performance and add a light web interface.*
- [x] Team-Level Discovery: Automatically find all game IDs for a given team.
- [x] Error Handling & Retries: Robust handling of network failures and site changes.
- [x] Web Dashboard: A simple FastAPI server to visualize the ingested data.
- [x] Packaging: Make the tool installable via `pip` or `poetry`.

## Phase 7: Continuous Integration & Delivery (Complete)
*Goal: Automate quality control and documentation deployment.*
- [x] Static Analysis: Integrate Ruff and Mypy for linting and type checking.
- [x] Automated Testing: Run pytest in GitHub Actions.
- [x] Documentation Site: Auto-deploy MkDocs site to GitHub Pages.
