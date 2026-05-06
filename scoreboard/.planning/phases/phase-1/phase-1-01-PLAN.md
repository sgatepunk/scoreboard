---
phase: phase-1
plan: 01
type: execute
wave: 1
depends_on: []
files_modified: [pyproject.toml, src/gc_ingester/main.py, src/gc_ingester/__init__.py]
autonomous: true
requirements: [PH1-01, PH1-02]

must_haves:
  truths:
    - "Poetry environment is initialized with playwright"
    - "CLI can be executed via poetry run gc-ingest --help"
    - "Playwright can successfully open a browser and navigate to a URL"
  artifacts:
    - path: "pyproject.toml"
      provides: "Project dependencies and metadata"
    - path: "src/gc_ingester/main.py"
      provides: "CLI entry point"
  key_links:
    - from: "src/gc_ingester/main.py"
      to: "playwright"
      via: "import sync_playwright"
---

<objective>
Setup the Python development environment using Poetry, install Playwright, and create a basic CLI scaffolding with a Playwright smoke test.

Purpose: Establish a solid foundation for the ingestion tool.
Output: Working Poetry environment and basic CLI.
</objective>

<execution_context>
@/home/ryan/.gemini/get-shit-done/workflows/execute-plan.md
</execution_context>

<context>
@.planning/ROADMAP.md
@.planning/phases/phase-1/RESEARCH.md
</context>

<tasks>

<task type="auto">
  <name>Task 1: Initialize Poetry and Dependencies</name>
  <files>pyproject.toml</files>
  <action>
    Initialize a new Poetry project.
    Add dependencies:
    - playwright
    - python-dotenv
    
    Then run 'playwright install chromium' to ensure the browser is available.
    
    Configure pyproject.toml to include a [tool.poetry.scripts] entry:
    gc-ingest = "gc_ingester.main:main"
  </action>
  <verify>
    poetry run gc-ingest --help
    (Note: This requires main.py to exist, so verify after Task 2)
  </verify>
  <done>
    pyproject.toml exists with required dependencies and script entry.
    playwright browsers are installed.
  </done>
</task>

<task type="auto">
  <name>Task 2: Create CLI Scaffolding and Smoke Test</name>
  <files>src/gc_ingester/main.py, src/gc_ingester/__init__.py</files>
  <action>
    Create the directory structure 'src/gc_ingester'.
    Implement 'main.py' with:
    - Basic argparse setup (subcommands: 'smoke-test').
    - 'smoke-test' command that uses playwright to open 'https://example.com' and print the page title.
    - Use 'sync_playwright' as recommended in RESEARCH.md for simplicity in CLI.
  </action>
  <verify>
    poetry run gc-ingest smoke-test
  </verify>
  <done>
    CLI exists and can successfully run a Playwright browser session.
  </done>
</task>

</tasks>

<verification>
Run 'poetry run gc-ingest smoke-test' and confirm it prints 'Example Domain' (or similar title).
</verification>

<success_criteria>
- Project environment is fully reproducible via 'poetry install'.
- Playwright is functional.
- CLI entry point is working.
</success_criteria>

<output>
After completion, create `.planning/phases/phase-1/phase-1-01-SUMMARY.md`
</output>
