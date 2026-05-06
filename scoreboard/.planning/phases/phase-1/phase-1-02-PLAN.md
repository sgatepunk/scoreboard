---
phase: phase-1
plan: 02
type: execute
wave: 2
depends_on: [phase-1-01]
files_modified: [src/gc_ingester/utils/storage.py, src/gc_ingester/interceptor.py, src/gc_ingester/main.py]
autonomous: true
requirements: [PH1-03, PH1-04]

must_haves:
  truths:
    - "Intercepted JSON responses are saved to the local filesystem"
    - "Files are partitioned by category and entity ID as per research"
    - "CLI command 'capture' triggers browser and saves network traffic"
  artifacts:
    - path: "src/gc_ingester/utils/storage.py"
      provides: "JSON persistence logic"
    - path: "src/gc_ingester/interceptor.py"
      provides: "Playwright network interception logic"
    - path: "data/raw/"
      provides: "Directory for raw data"
  key_links:
    - from: "src/gc_ingester/interceptor.py"
      to: "src/gc_ingester/utils/storage.py"
      via: "import save_raw_json"
    - from: "src/gc_ingester/main.py"
      to: "src/gc_ingester/interceptor.py"
      via: "import run_interceptor"
---

<objective>
Implement the core network interception and data persistence logic.

Purpose: Capture and store raw JSON data from GameChanger's internal APIs.
Output: Integrated capture command in CLI.
</objective>

<execution_context>
@/home/ryan/.gemini/get-shit-done/workflows/execute-plan.md
</execution_context>

<context>
@.planning/ROADMAP.md
@.planning/phases/phase-1/RESEARCH.md
@.planning/phases/phase-1/phase-1-01-SUMMARY.md
</context>

<tasks>

<task type="auto">
  <name>Task 1: Implement Storage Layer</name>
  <files>src/gc_ingester/utils/storage.py</files>
  <action>
    Create 'src/gc_ingester/utils/storage.py'.
    Implement 'save_raw_json(data, category, entity_id)':
    - Creates directory 'data/raw/{category}/{entity_id}/'.
    - Saves 'data' as JSON with a timestamped filename (YYYYMMDD_HHMMSS.json).
    - Returns the path to the saved file.
    Partitioning is critical to avoid flat folder performance issues.
  </action>
  <verify>
    Write a small temporary script to call 'save_raw_json' with dummy data and verify file creation in 'data/raw/'.
  </verify>
  <done>
    Storage utility is functional and follows partitioning rules.
  </done>
</task>

<task type="auto">
  <name>Task 2: Implement Interceptor Logic</name>
  <files>src/gc_ingester/interceptor.py</files>
  <action>
    Create 'src/gc_ingester/interceptor.py'.
    Implement 'run_interceptor(url, timeout=30000)':
    - Use 'sync_playwright'.
    - Launch chromium (headless=True by default, but allow override).
    - Setup 'page.on("response", ...)' callback.
    - Callback should:
      1. Check if response URL contains 'api.team-manager.gc.com'.
      2. Check if content-type is 'application/json'.
      3. Capture JSON payload.
      4. Extract category/entity_id from URL if possible, or use 'general' as fallback.
      5. Call 'save_raw_json'.
    - Navigate to the provided URL and wait for the timeout or a specific signal.
  </action>
  <verify>
    Unit test or manual run against a site that returns JSON (like 'https://httpbin.org/json') to ensure interception and storage work.
  </verify>
  <done>
    Interception logic can capture JSON and trigger the storage layer.
  </done>
</task>

<task type="auto">
  <name>Task 3: Integrate into CLI</name>
  <files>src/gc_ingester/main.py</files>
  <action>
    Update 'main.py' to add the 'capture' command:
    - Arguments: 'url' (required).
    - Optional flags: '--headless/--no-headless', '--timeout'.
    - Calls 'run_interceptor(url, ...)'.
  </action>
  <verify>
    poetry run gc-ingest capture --headless https://httpbin.org/json
    Check if a JSON file appears in 'data/raw/'.
  </verify>
  <done>
    CLI is fully functional for capturing network traffic.
  </done>
</task>

</tasks>

<verification>
Run 'poetry run gc-ingest capture https://web.gc.com/games/some-game-id' (if available) or a mock URL and verify files are created in 'data/raw/'.
</verification>

<success_criteria>
- Raw JSON from specific domains is automatically captured and saved.
- File system structure is clean and partitioned.
- Tool can be run from CLI.
</success_criteria>

<output>
After completion, create `.planning/phases/phase-1/phase-1-02-SUMMARY.md`
</output>
