# Research Summary: GameChanger (gc.com) Data Ingestion

**Domain:** Sports Data / Softball Data Ingestion
**Researched:** 2024-05-06
**Overall confidence:** MEDIUM

## Executive Summary

GameChanger (gc.com / web.gc.com) is a "closed" ecosystem with no official public API. Data ingestion must rely on either official manual exports (CSV/PDF) or unofficial scraping/API interception methods. The modern platform (web.gc.com) is a Single Page Application (SPA) that communicates with a private REST API (`api.team-manager.gc.com`).

While community-driven Python clients exist, they face significant hurdles due to complex authentication (`gc-token` JWT) and request signing (`gc-signature` header). The most reliable automated method for data ingestion is using browser automation (Playwright/Puppeteer) to intercept network traffic from an authenticated session.

## Key Findings

**Stack:** Python with Playwright for network interception, or the community `gamechanger-client` library (requires manual token extraction).
**Architecture:** Data is fetched via internal REST endpoints returning JSON. Structure includes teams, rosters, schedules, and per-play event streams.
**Critical pitfall:** Request signing (`gc-signature`) and session token expiration make standalone scripts highly fragile and difficult to maintain.

## Implications for Roadmap

Based on research, suggested phase structure:

1. **Phase 1: Manual/Semi-Automated Ingestion** - Focus on parsing official CSV and PDF exports. This provides high reliability and follows TOS.
   - Addresses: Season stats, Box scores.
   - Avoids: Reverse-engineering the signed API.

2. **Phase 2: Browser-Based Scraping** - Implement Playwright-based scraper to automate login and intercept JSON data from `web.gc.com`.
   - Addresses: Play-by-play data, Live scoreboards.
   - Avoids: Fragile standalone API clients.

3. **Phase 3: Integration & Dashboarding** - Transform ingested data into a unified format for the scoreboard system.

**Phase ordering rationale:**
- Starting with manual exports ensures a baseline of data without fighting security measures. Moving to browser automation provides the richest data (play-by-play) while bypassing the need to solve cryptographic signatures.

## Confidence Assessment

| Area | Confidence | Notes |
|------|------------|-------|
| API Availability | HIGH | Confirmed no public API exists. |
| URL Patterns | HIGH | Patterns for web.gc.com are well-identified. |
| Data Structure | MEDIUM | Inferred from community research; JSON schema is undocumented. |
| Scraping Challenges | HIGH | Clear evidence of JWT tokens and signed headers. |

## Gaps to Address

- The exact logic of the `gc-signature` header remains largely undocumented/obfuscated.
- "Public" vs "Private" endpoint permissions need further testing to see what data is accessible without a session token.
