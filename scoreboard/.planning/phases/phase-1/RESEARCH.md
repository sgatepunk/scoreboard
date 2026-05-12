# Phase 1: Foundation & Interception - Research

**Researched:** 2024-05-14
**Domain:** Python, Playwright, GameChanger API
**Confidence:** HIGH

## Summary

This research confirms the feasibility of using Playwright to intercept GameChanger's internal API traffic. By leveraging Playwright's network interception capabilities, we can bypass the complex `gc-signature` requirements of direct API calls. The standard Python stack for this type of work involves Poetry for dependency management and a structured local filesystem for caching raw JSON responses.

**Primary recommendation:** Use Poetry for project management and Playwright's `page.on("response", callback)` pattern to capture and save raw JSON data from `api.team-manager.gc.com`.

## Standard Stack

### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| Python | 3.10+ | Language | Modern features, strong async support. |
| Playwright | 1.44+ | Automation/Interception | Best-in-class for network interception and headless browser control. |
| Poetry | 1.8+ | Package Management | Reliable locking, clean environments, unified metadata. |

### Supporting
| Library | Version | Purpose | When to Use |
|---------|---------|---------|--------------|
| pydantic | 2.x | Data Validation | For parsing intercepted JSON into typed models (Phase 2). |
| python-dotenv | 1.0+ | Env Management | Storing paths or basic config. |

### Alternatives Considered
| Instead of | Could Use | Tradeoff |
|------------|-----------|----------|
| Poetry | requirements.txt | requirements.txt is universal but lacks robust dependency locking and environment management. |
| Selenium | Playwright | Playwright has much better native support for network interception (Chrome DevTools Protocol). |

**Installation:**
```bash
pip install poetry
poetry init
poetry add playwright
poetry run playwright install chromium
```

## Architecture Patterns

### Recommended Project Structure
```
.
├── pyproject.toml
├── .env
├── src/
│   └── gc_ingester/
│       ├── __init__.py
│       ├── main.py          # Entry point (CLI)
│       ├── interceptor.py   # Playwright logic
│       └── utils/
│           └── storage.py   # JSON saving logic
├── data/
│   └── raw/                 # Immutable JSON responses
│       ├── games/
│       └── teams/
└── tests/
```

### Pattern 1: Network Interception
**What:** Using `page.on("response", ...)` to listen for specific JSON payloads.
**When to use:** To capture data from internal APIs that are protected by complex signatures.
**Example:**
```python
# Source: https://playwright.dev/python/docs/network#network-events
def handle_response(response):
    if "api.team-manager.gc.com" in response.url and response.status == 200:
        if "application/json" in response.headers.get("content-type", ""):
            print(f"Captured: {response.url}")
            # data = response.json()
            # save_to_disk(data)

page.on("response", handle_response)
page.goto("https://web.gc.com/games/...")
```

### Pattern 2: Manual Login & Session Persistence
**What:** Running in non-headless mode for the first run to allow manual login, then saving the session state.
**When to use:** When automated login is too complex or risky.
**Example:**
```python
# Initial login run
context = browser.new_context()
page = context.new_page()
page.goto("https://web.gc.com/login")
input("Log in manually in the browser window, then press Enter here...")
context.storage_state(path="auth.json")

# Subsequent runs
context = browser.new_context(storage_state="auth.json")
```

## Don't Hand-Roll

| Problem | Don't Build | Use Instead | Why |
|---------|-------------|-------------|-----|
| Authentication Persistence | Custom Cookie Saver | `context.storage_state` | Handles cookies AND local storage correctly. |
| Browser Management | Custom Subprocess | Playwright | Robust process management and CDP integration. |
| Data Validation | Manual Dict Access | Pydantic | GC JSON is deeply nested; Pydantic simplifies extraction. |

## Common Pitfalls

### Pitfall 1: Headless Detection
**What goes wrong:** GameChanger might block requests if it detects a headless browser.
**How to avoid:** Use `playwright-stealth` if needed, or start with `headless=False` for critical operations.

### Pitfall 2: Async/Sync Mismatch
**What goes wrong:** Mixing Playwright's async API with sync script logic can cause hanging.
**How to avoid:** Stick to either `sync_api` or `async_api` consistently. For CLI tools, `sync_api` is often simpler.

### Pitfall 3: Large Folder Sizes
**What goes wrong:** Saving thousands of JSON files in a single `raw/` directory slows down the OS.
**How to avoid:** Partition by ID or Date (e.g., `data/raw/games/{game_id}/{timestamp}.json`).

## Code Examples

### JSON Capture and Save
```python
import json
import os
from datetime import datetime

def save_raw_json(data, category, entity_id):
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    dir_path = f"data/raw/{category}/{entity_id}"
    os.makedirs(dir_path, exist_ok=True)
    
    file_path = f"{dir_path}/{timestamp}.json"
    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)
    return file_path
```

## State of the Art

| Old Approach | Current Approach | When Changed | Impact |
|--------------|------------------|--------------|--------|
| BeautifulSoup | Playwright Interception | Recent | Bypasses client-side rendering and obfuscation. |
| Selenium | Playwright | 2020+ | Faster, more reliable, better interception tools. |

## Open Questions

1. **GC Token Expiration**
   - What we know: `Gc-Token` is used for auth.
   - What's unclear: How long the token lasts when saved via `storage_state`.
   - Recommendation: Test persistence over 24-48 hours.

2. **Public vs Private Data**
   - What we know: Some data is available at `/public/` endpoints.
   - What's unclear: If all softball game data requires a login.
   - Recommendation: Test interception on a public game URL without `auth.json`.

## Sources

### Primary (HIGH confidence)
- `playwright.dev` - Official documentation for Network Interception and Storage State.
- `python-poetry.org` - Dependency management best practices.
- `reddit.com/r/GameChangerApp` - Community discussions on API endpoints.

### Secondary (MEDIUM confidence)
- `api.team-manager.gc.com` - Endpoints identified via reverse engineering threads.

## Metadata

**Confidence breakdown:**
- Standard stack: HIGH - Industry standard for Python scraping.
- Architecture: HIGH - Proven patterns for data ingestion.
- Pitfalls: MEDIUM - Based on general scraping experience and GC-specific community reports.

**Research date:** 2024-05-14
**Valid until:** 2024-06-14
