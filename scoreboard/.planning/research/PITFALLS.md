# Domain Pitfalls: GameChanger Scraping

**Domain:** Sports Data / GameChanger
**Researched:** 2024-05-06

## Critical Pitfalls

### Pitfall 1: Cryptographic Request Signing (`gc-signature`)
**What goes wrong:** Standalone scripts fail with 401 or 403 errors even with a valid JWT.
**Why it happens:** GameChanger uses an obfuscated JS routine to sign requests with a timestamp and payload-specific hash.
**Consequences:** Complete failure of data ingestion.
**Prevention:** Use browser automation (Playwright) to perform requests, allowing the site's own JS to generate the signature.

### Pitfall 2: Short-Lived Session Tokens
**What goes wrong:** Ingestion works for a few minutes then fails.
**Why it happens:** `GC_TOKEN` (JWT) has a short expiry time (often minutes or hours).
**Consequences:** Incomplete game data; script crashes mid-game.
**Prevention:** Implement an automated login flow using Playwright or use a persistent browser profile that can refresh tokens.

## Moderate Pitfalls

### Pitfall 1: Dynamic In-Game Logic (DP/Flex in Softball)
**What goes wrong:** Roster sync or lineup data is misinterpreted.
**Why it happens:** Softball has complex substitution rules (DP/Flex) that may not map cleanly to standard baseball lineup logic in raw JSON.
**Prevention:** Verify data against multiple game types; handle `null` or missing player IDs gracefully.

### Pitfall 2: Coordinate Mapping
**What goes wrong:** Hit charts look "mirrored" or offset.
**Why it happens:** GameChanger's internal (x, y) coordinates for hits may be relative to a specific image size or field orientation.
**Prevention:** Perform calibration with known hit locations before trusting raw coordinate data.

## Minor Pitfalls

### Pitfall 1: API Endpoint Changes
**What goes wrong:** Scripts break after site updates.
**Prevention:** Keep a list of key "marker" endpoints; use automated tests to detect changes in response structure.

## Phase-Specific Warnings

| Phase Topic | Likely Pitfall | Mitigation |
|-------------|---------------|------------|
| Auth | MFA Block | Use manual login once to establish a persistent session file. |
| Ingestion | IP Rate Limiting | Add human-like delays and randomization to browser navigation. |
| Parsing | PDF Layout Changes | Use OCR or robust "anchor-based" parsing for PDFs rather than absolute coordinates. |

## Sources

- [r/GameChangerApp](https://reddit.com/r/GameChangerApp)
- [Personal developer blogs on reverse-engineering GC](https://paulsnider.net)
