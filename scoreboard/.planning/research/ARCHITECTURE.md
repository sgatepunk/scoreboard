# Architecture Patterns: GameChanger Ingestion

**Domain:** Sports Data
**Researched:** 2024-05-06

## Recommended Architecture: Interception-Based Ingestion

The recommended approach is an **In-Browser Network Interception** pattern. This bypasses the need to reverse-engineer GameChanger's internal cryptographic request signing.

### Component Boundaries

| Component | Responsibility | Communicates With |
|-----------|---------------|-------------------|
| Playwright Runner | Spawns browser, logs in, navigates to target URL. | web.gc.com |
| Network Interceptor | Listens for specific API responses (JSON). | Playwright Runner |
| Data Transformer | Normalizes raw JSON into project-specific format. | Network Interceptor |
| Persistence Layer | Stores normalized stats and game events. | Data Transformer |

### Data Flow

1. **Trigger:** System detects a game is scheduled to start.
2. **Execution:** Playwright spawns a Chromium instance and navigates to `https://web.gc.com/teams/{TEAM_ID}/live`.
3. **Capture:** The interceptor watches for responses from `api.team-manager.gc.com/games/{GAME_ID}/events`.
4. **Processing:** Raw JSON events (e.g., `event_type: "pitch"`) are converted to human-readable states (e.g., "Strike 1").
5. **Output:** The result is pushed to a live database or message queue.

## Patterns to Follow

### Pattern: The "Piggyback" Auth
**What:** Use a persistent browser context to maintain session cookies/JWTs.
**When:** To avoid re-solving MFA or login challenges on every run.
**Example:**
```python
from playwright.sync_api import sync_playwright

def intercept_data(team_id):
    with sync_playwright() as p:
        # Use persistent context to keep login session
        browser = p.chromium.launch_persistent_context(user_data_dir="./user_data")
        page = browser.new_page()
        
        # Intercept network responses
        page.on("response", lambda response: 
            print(response.url) if "api.team-manager.gc.com" in response.url else None)
        
        page.goto(f"https://web.gc.com/teams/{team_id}/live")
        page.wait_for_timeout(60000) # Keep open for live data
```

## Anti-Patterns to Avoid

### Anti-Pattern: Direct Request Emulation
**What:** Sending requests to the API via `requests` or `axios` without a browser.
**Why bad:** GameChanger requires a `gc-signature` header which is a cryptographic hash of the request. Emulating this is fragile and breaks whenever they update their obfuscated JS.
**Instead:** Use Playwright to let the real GameChanger code handle the signing.

## Sources

- [Playwright Documentation: Network Interception](https://playwright.dev/docs/network)
- [r/GameChangerApp community findings](https://reddit.com/r/GameChangerApp)
