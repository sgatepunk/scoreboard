# Phase 2: Data Structuring & CLI - Research

**Researched:** 2024-05-06
**Domain:** Data Modeling & CLI Design
**Confidence:** HIGH

## Summary

This phase focuses on transforming raw captured JSON data from GameChanger (GC) into structured, validated internal models and providing a user-friendly CLI to interact with the data. Research confirms that while the GC API is internal and undocumented, the structures for Teams, Games, and Events are consistent and can be reliably modeled using Pydantic.

**Primary recommendation:** Use **Pydantic V2** for data modeling and **Typer** for the CLI expansion. Implement a two-stage parsing process: first to a "Raw" model matching GC's structure, then to a "Domain" model for application use.

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Pydantic | 2.x | Data validation & modeling | Type safety, easy serialization, and excellent performance. |
| Typer | 0.9+ | CLI Framework | Built on Click but uses type hints for a better developer experience. |
| Pandas | 2.x | Data transformation | Industry standard for CSV export and tabular data manipulation. |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| Rich | Latest | CLI Formatting | For progress bars, tables, and colored output in the terminal. |
| PyArrow | Latest | Efficient storage | If exporting to Parquet or handling very large datasets. |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Typer | Click | Click is the foundation of Typer; use directly only if Typer's type-hint magic is undesired. |
| Pydantic | Dataclasses | Dataclasses are built-in but lack validation and easy JSON serialization. |
| Pandas | csv module | `csv` is lighter but requires more boilerplate for complex transformations. |

**Installation:**
```bash
pip install pydantic typer pandas rich
```

## Architecture Patterns

### Recommended Project Structure
```
src/gc_ingester/
├── models/
│   ├── base.py       # Shared base models/config
│   ├── team.py       # Team and Player models
│   ├── game.py       # Game metadata models
│   └── event.py      # Play-by-play event models
├── parsers/
│   ├── transformer.py # Logic to convert Raw -> Domain models
│   └── factory.py     # Dispatches JSON to correct parser
├── exporters/
│   ├── csv_exporter.py
│   └── json_exporter.py
└── cli/
    ├── main.py       # Entry point
    └── commands/     # Subcommands (capture, parse, export)
```

### Pattern 1: Raw-to-Domain Mapping
**What:** Separate models for "Raw API response" and "Internal Domain Object".
**When to use:** Always, since internal APIs (like GC's) are often messy, inconsistently named, or overly nested.
**Example:**
```python
from pydantic import BaseModel, Field

# Matches the API exactly
class RawTeam(BaseModel):
    id: str
    name: str
    roster: list[dict]

# What our app actually wants to use
class Team(BaseModel):
    team_id: str = Field(alias="id")
    display_name: str = Field(alias="name")
    players: list[Player]
```

### Anti-Patterns to Avoid
- **Dictionary Soup:** Passing raw `dict` objects around the codebase. This leads to `KeyError` and makes refactoring impossible.
- **Direct Model Exposure:** Using the raw API model throughout the UI/Export layer. If the API changes, everything breaks.

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| JSON Validation | Custom `if/else` checks | Pydantic | Handles nested types, coercion, and error reporting. |
| Argument Parsing | `sys.argv` or `argparse` | Typer | Automatic help text, type-casting, and shell completion. |
| Datetime Parsing | `datetime.strptime` | Pydantic / ISO8601 | Pydantic's `datetime` type handles most formats automatically. |
| CSV Generation | Manual string joining | Pandas / `csv` | Handles escaping, headers, and encoding correctly. |

## Common Pitfalls

### Pitfall 1: API Schema Drift
**What goes wrong:** GameChanger updates their internal API and adds a new required field or renames an existing one.
**How to avoid:** Use `extra="ignore"` or `extra="allow"` in Pydantic `ConfigDict` to prevent crashes on unknown fields. Use `Optional[]` for any field that isn't strictly guaranteed.

### Pitfall 2: Timezone Ambiguity
**What goes wrong:** Game times are returned in UTC but displayed in local time.
**How to avoid:** Always use timezone-aware `datetime` objects. Store as UTC, convert only at the presentation layer.

### Pitfall 3: Event Stream Complexity
**What goes wrong:** A "Play" event might be a correction of a previous event (e.g., changing a "Ball" to a "Strike").
**How to avoid:** Research suggests checking for `sequence_id` or `version` fields in the GC events to ensure only the latest version of a play is counted.

## Code Examples

### Pydantic Model for a Game
```python
# Source: Derived from research on api.team-manager.gc.com responses
from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class Score(BaseModel):
    team_score: int = Field(alias="teamScore")
    opponent_score: int = Field(alias="opponentScore")

class Game(BaseModel):
    game_id: str = Field(alias="id")
    start_time: datetime = Field(alias="startTime")
    opponent_name: str = Field(alias="opponentName")
    home_away: str = Field(alias="homeAway")
    status: str
    score: Optional[Score] = None
    is_scored: bool = Field(alias="isScored")
```

### Typer CLI Structure
```python
import typer

app = typer.Typer()

@app.command()
def parse(file: str, output_format: str = "json"):
    """Parse a raw JSON file and export to specified format."""
    typer.echo(f"Parsing {file} into {output_format}...")

if __name__ == "__main__":
    app()
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| `argparse` | `Typer` / `Click` | 2020+ | Better DX, faster development. |
| `marshmallow`| `Pydantic V2` | 2023 | Significant performance boost (Rust core). |
| `os.path` | `pathlib` | Python 3.4 | Object-oriented path manipulation. |

## Open Questions

1. **How does GC handle play corrections?**
   - What we know: The event stream exists.
   - What's unclear: If there is an explicit "correction" event type or if events are just replaced in the stream.
   - Recommendation: Log multiple captures of the same game to observe how the stream changes.

2. **Is there a schema for 'Box Score' specifically?**
   - What we know: GC generates PDF box scores.
   - What's unclear: If there is a single "Box Score" JSON endpoint or if we must aggregate it from the event stream.
   - Recommendation: Search for `.../stats` endpoint which likely contains the aggregated data.

## Sources

### Primary (HIGH confidence)
- [Pydantic Documentation](https://docs.pydantic.dev/latest/) - Modeling and validation.
- [Typer Documentation](https://typer.tiangolo.com/) - CLI design.

### Secondary (MEDIUM confidence)
- [r/GameChangerApp community findings](https://reddit.com/r/GameChangerApp) - API endpoint structures.
- [TheAlanNix/gamechanger-client](https://github.com/TheAlanNix/gamechanger-client) - Reference for Python modeling of GC data.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH - Industry standards for Python data engineering.
- Architecture: HIGH - Well-proven patterns for API integration.
- Pitfalls: MEDIUM - Based on general sports data experience and community reports.

**Research date:** 2024-05-06
**Valid until:** 2024-06-05
