---
phase: phase-3
plan: 01
type: execute
wave: 1
depends_on: [phase-2-02]
files_modified: [src/gc_ingester/cli/main.py, src/gc_ingester/discovery.py, src/gc_ingester/interceptor.py]
autonomous: true
requirements: [PH3-01]

must_haves:
  truths:
    - "User can run 'gc-ingest discover [TEAM_URL]' to see a list of game IDs/links"
    - "Discovery logic handles modern web.gc.com team pages"
    - "Discovery identifies 'completed' vs 'scheduled' games"
  artifacts:
    - path: "src/gc_ingester/discovery.py"
      provides: "Team schedule scraping/interception logic"
---

<objective>
Implement Team-Level Discovery to automatically find game IDs for a given team. This reduces the manual effort of finding individual game URLs.
</objective>

<execution_context>
@/home/ryan/.gemini/get-shit-done/workflows/execute-plan.md
</execution_context>

<context>
@.planning/ROADMAP.md
@.planning/phases/phase-3/RESEARCH.md
</context>

<tasks>

<task type="auto">
  <name>Task 1: Implement Discovery Logic</name>
  <files>src/gc_ingester/discovery.py</files>
  <action>
    1. Create `src/gc_ingester/discovery.py`.
    2. Implement `discover_games(team_url: str, headless: bool = True)` function:
       - Use Playwright to navigate to the team's schedule page.
       - Intercept network responses looking for JSON data containing game lists (e.g., endpoints like `v3/teams/.../events`).
       - Fallback: Scrape the DOM for links matching `web.gc.com/games/[id]`.
       - Return a list of dictionaries containing `game_id`, `date`, `opponent`, and `status`.
  </action>
  <verify>
    Create a mock test or run against a known public team URL to verify game IDs are extracted.
  </verify>
  <done>
    `discovery.py` can reliably extract game information from a team page.
  </done>
</task>

<task type="auto">
  <name>Task 2: Integrate Discovery into CLI</name>
  <files>src/gc_ingester/cli/main.py</files>
  <action>
    1. Add `discover` command to `src/gc_ingester/cli/main.py`.
    2. Use `Rich` to display the discovered games in a table.
    3. Add an optional `--export [PATH]` to save the list of game URLs to a file.
    4. Add a `--capture-all` flag to immediately trigger `capture` for all discovered completed games.
  </action>
  <verify>
    Run `gc-ingest discover [URL]` and verify table output.
    Run `gc-ingest discover [URL] --export games.txt` and verify file content.
  </verify>
  <done>
    The CLI supports team-level game discovery and batch capture.
  </done>
</task>

</tasks>

<success_criteria>
- `gc-ingest discover` works for modern GameChanger team URLs.
- Discovered games are displayed with relevant metadata (Date, Opponent, Status).
- Batch capture works for multiple games sequentially.
</success_criteria>

<output>
After completion, create `.planning/phases/phase-3/phase-3-01-SUMMARY.md`
</output>
