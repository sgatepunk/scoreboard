# Feasibility Assessment: GameChanger Data Ingestion

**Verdict:** YES (with conditions)
**Confidence:** MEDIUM

## Summary

Automated ingestion of GameChanger data is technically feasible but requires a non-standard approach. Because there is no public API and the site uses cryptographic request signing, a traditional REST client is not viable. Instead, using browser automation (Playwright) to intercept data from the live web portal is the most robust path forward.

## Requirements

| Requirement | Status | Notes |
|-------------|--------|-------|
| Access to Team Data | AVAILABLE | Requires a valid GameChanger account with access to the target team. |
| API Endpoints | PARTIAL | Endpoints are known but undocumented and require signatures. |
| Real-time Data | AVAILABLE | The `/events` stream provides play-by-play data. |
| Data Export | AVAILABLE | Staff can manually export CSV/PDF for baseline data. |

## Blockers

| Blocker | Severity | Mitigation |
|---------|----------|------------|
| Request Signing (`gc-signature`) | HIGH | Use Playwright to intercept responses rather than making direct requests. |
| Authentication MFA | MEDIUM | Use a persistent browser profile to bypass repeated MFA prompts. |
| Terms of Service | MEDIUM | Ensure scraping frequency is low and mimics human behavior; prioritize official exports where possible. |

## Recommendation

Proceed with a **Dual-Path Strategy**:
1. **Short-term:** Build parsers for the official CSV and PDF exports. This is 100% reliable and sanctioned.
2. **Long-term:** Develop a Playwright-based service to intercept the live event stream for real-time scoreboard updates.

## Sources

- [Playwright documentation](https://playwright.dev)
- [GameChanger Community Forums](https://reddit.com/r/GameChangerApp)
