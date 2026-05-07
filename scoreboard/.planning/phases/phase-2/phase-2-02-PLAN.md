---
phase: phase-2
plan: 02
type: execute
wave: 2
depends_on: [phase-2-01]
files_modified: [src/gc_ingester/main.py, src/gc_ingester/cli/main.py, src/gc_ingester/exporters/csv_exporter.py, src/gc_ingester/exporters/json_exporter.py]
autonomous: true
requirements: [PH2-03, PH2-04]

must_haves:
  truths:
    - "User can run 'gc-ingest parse' to convert raw JSON to CSV/JSON formats"
    - "CLI provides clear help and error messages using Typer and Rich"
    - "Exported CSV files can be opened in standard spreadsheet software"
  artifacts:
    - path: "src/gc_ingester/cli/main.py"
      provides: "Typer CLI entry point"
    - path: "src/gc_ingester/exporters/csv_exporter.py"
      provides: "Pandas-based CSV generation"
  key_links:
    - from: "src/gc_ingester/cli/main.py"
      to: "src/gc_ingester/parsers/factory.py"
      via: "invoking parsing logic"
    - from: "src/gc_ingester/cli/main.py"
      to: "src/gc_ingester/exporters/csv_exporter.py"
      via: "invoking export logic"
---

<objective>
Refactor the CLI to use Typer and implement multi-format export functionality. This plan completes the "User-friendly CLI" goal by providing commands to transform and export the captured data.

Purpose: Provide a polished interface for users to interact with the captured data.
Output: A CLI with 'capture', 'parse', and 'export' capabilities, supporting CSV and structured JSON outputs.
</objective>

<execution_context>
@/home/ryan/.gemini/get-shit-done/workflows/execute-plan.md
</execution_context>

<context>
@.planning/ROADMAP.md
@.planning/phases/phase-2/phase-2-RESEARCH.md
@.planning/phases/phase-2/phase-2-01-SUMMARY.md
@src/gc_ingester/main.py
</context>

<tasks>

<task type="auto">
  <name>Task 1: Refactor CLI to Typer</name>
  <files>src/gc_ingester/main.py, src/gc_ingester/cli/main.py</files>
  <action>
    1. Create `src/gc_ingester/cli/main.py`:
       - Initialize `typer.Typer()`.
       - Migrate `smoke-test` command.
       - Migrate `capture` command (calling logic from `src/gc_ingester/interceptor.py`).
       - Add a new `parse` command that takes a file path and an optional `--format` (default: json).
    2. Update `src/gc_ingester/main.py`:
       - Refactor to be a simple shim that calls the Typer app in `src/gc_ingester/cli/main.py`.
    3. Update `pyproject.toml` `[project.scripts]` to point to the new CLI entry point if necessary (usually `gc_ingester.main:main` is fine if it wraps the app).
  </action>
  <verify>
    Run `gc-ingest --help` and verify all commands are listed.
    Run `gc-ingest smoke-test` to ensure Playwright still works.
  </verify>
  <done>
    The CLI is migrated to Typer and the basic command structure is in place.
  </done>
</task>

<task type="auto">
  <name>Task 2: Implement Exporters and Parse Command</name>
  <files>src/gc_ingester/exporters/csv_exporter.py, src/gc_ingester/exporters/json_exporter.py, src/gc_ingester/cli/main.py</files>
  <action>
    1. Implement `src/gc_ingester/exporters/json_exporter.py`:
       - Use Pydantic's `model_dump_json()` to export models to a clean, structured JSON file.
    2. Implement `src/gc_ingester/exporters/csv_exporter.py`:
       - Use `Pandas` to flatten Pydantic models (e.g., extracting list of Plays from a Game) and export to CSV.
       - Ensure headers are human-readable.
    3. Finalize `parse` command in `src/gc_ingester/cli/main.py`:
       - Integrate `ParserFactory` from Phase 2-01.
       - Call the appropriate exporter based on the `--format` argument.
       - Use `Rich` for pretty-printing progress and success messages.
  </action>
  <verify>
    Run `gc-ingest parse data/raw/your-file.json --format csv`. Verify that a CSV file is created and contains expected columns.
  </verify>
  <done>
    Users can parse raw JSON files into structured CSV or JSON outputs via the CLI.
  </done>
</task>

</tasks>

<verification>
Perform a full end-to-end test:
1. `gc-ingest capture https://example.com` (to ensure capture still works).
2. Manually verify a JSON file exists in `data/raw/`.
3. `gc-ingest parse data/raw/.../file.json --format csv`.
4. Inspect the resulting CSV.
</verification>

<success_criteria>
- CLI uses Typer with subcommands: `capture`, `parse`, `smoke-test`.
- `parse` command supports `--format json` and `--format csv`.
- CSV output is tabular and readable.
- Errors (missing files, invalid JSON) are handled gracefully.
</success_criteria>

<output>
After completion, create `.planning/phases/phase-2/phase-2-02-SUMMARY.md`
</output>
