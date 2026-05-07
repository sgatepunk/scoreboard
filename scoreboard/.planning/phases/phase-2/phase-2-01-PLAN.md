---
phase: phase-2
plan: 01
type: execute
wave: 1
depends_on: []
files_modified: [pyproject.toml, src/gc_ingester/models/base.py, src/gc_ingester/models/game.py, src/gc_ingester/models/team.py, src/gc_ingester/models/event.py, src/gc_ingester/parsers/transformer.py, src/gc_ingester/parsers/factory.py]
autonomous: true
requirements: [PH2-01, PH2-02]

must_haves:
  truths:
    - "Raw GC JSON files can be loaded and validated into Pydantic models"
    - "Models correctly handle field aliasing from GC's internal API naming"
    - "Transformers can convert messy raw structures into clean domain objects"
  artifacts:
    - path: "src/gc_ingester/models/game.py"
      provides: "Game metadata modeling"
    - path: "src/gc_ingester/parsers/transformer.py"
      provides: "Mapping logic from Raw -> Domain"
    - path: "src/gc_ingester/parsers/factory.py"
      provides: "Automated parsing dispatch"
  key_links:
    - from: "src/gc_ingester/parsers/factory.py"
      to: "src/gc_ingester/models/game.py"
      via: "import and instantiation"
---

<objective>
Establish the core data models and parsing logic for GameChanger data using Pydantic V2. This plan creates the foundation for transforming raw intercepted network traffic into structured, type-safe Python objects.

Purpose: Decouple the application from the messy and inconsistent GC internal API structure.
Output: A set of Pydantic models and a transformer layer that produces clean "Domain" objects.
</objective>

<execution_context>
@/home/ryan/.gemini/get-shit-done/workflows/execute-plan.md
</execution_context>

<context>
@.planning/ROADMAP.md
@.planning/phases/phase-2/phase-2-RESEARCH.md
@src/gc_ingester/main.py
</context>

<tasks>

<task type="auto">
  <name>Task 1: Setup Dependencies and Core Models</name>
  <files>pyproject.toml, src/gc_ingester/models/base.py, src/gc_ingester/models/game.py, src/gc_ingester/models/team.py, src/gc_ingester/models/event.py</files>
  <action>
    1. Update `pyproject.toml`: Add `pydantic`, `typer`, `pandas`, `rich`. Remove `argparse`. Run `poetry update`.
    2. Create `src/gc_ingester/models/base.py`: Define a `GCBaseModel` with `ConfigDict(populate_by_name=True, extra='ignore')`.
    3. Implement `src/gc_ingester/models/game.py`, `team.py`, and `event.py` following the research recommendations.
    - Use `Field(alias="...")` to map GC's camelCase or inconsistent keys to snake_case.
    - Focus on core entities: Game (id, startTime, opponentName), Team (id, name, roster), and Event (sequenceId, type, description).
  </action>
  <verify>
    `poetry run python -c "from gc_ingester.models.game import Game; print('Models loaded')"`
  </verify>
  <done>
    Dependencies are installed and basic entity models exist with correct aliasing.
  </done>
</task>

<task type="auto">
  <name>Task 2: Implement Transformer and Parser Factory</name>
  <files>src/gc_ingester/parsers/transformer.py, src/gc_ingester/parsers/factory.py</files>
  <action>
    1. Implement `src/gc_ingester/parsers/transformer.py`:
       - Create `BaseTransformer` class.
       - Implement specific transformers (e.g., `GameTransformer`) that take a raw dictionary and return a validated Domain model.
       - Handle common GC pitfalls: timezone awareness for start times and optional scores.
    2. Implement `src/gc_ingester/parsers/factory.py`:
       - Create a `ParserFactory` that reads a JSON file from disk.
       - Detect the "type" of GC data (e.g., by checking for specific keys like 'game_id' or 'roster').
       - Dispatch to the correct transformer and return the model instance.
  </action>
  <verify>
    Create a temporary test script that loads the sample JSON in `data/raw/` and attempts to parse it using the factory.
  </verify>
  <done>
    Raw JSON files can be automatically dispatched to transformers and converted into validated Pydantic objects.
  </done>
</task>

</tasks>

<verification>
Verify that a raw JSON file (mock or captured) can be loaded into a `Game` or `Team` model without validation errors. Ensure that `extra='ignore'` prevents crashes on unexpected fields from GC's API.
</verification>

<success_criteria>
- Models exist for Game, Team, and Event.
- Transformer logic is separated from model definitions.
- Parser Factory can load a JSON file and return a Pydantic model.
- `poetry run` works with the new dependencies.
</success_criteria>

<output>
After completion, create `.planning/phases/phase-2/phase-2-01-SUMMARY.md`
</output>
