# Phase 3 Research: Advanced Ingestion & Team Discovery

## Goal
Automate the discovery of all game IDs/URLs for a given team on GameChanger. This avoids the need for users to manually provide individual game URLs.

## Research Areas

### 1. Team Page Structure
- **URL Pattern**: What is the standard URL for a team page? (e.g., `gc.com/t/[team-id]`, `gc.com/teams/[slug]`)
- **Schedule Section**: Where is the list of past and upcoming games located in the DOM?
- **Pagination/Infinite Scroll**: Does the team page use pagination or infinite scroll for older games?

### 2. Extraction Strategy
- **Playwright Selectors**: Identify robust CSS/XPath selectors for game links.
- **Interception Opportunity**: Can we intercept a "schedule" or "games" JSON API call when the team page loads? This might be cleaner than DOM scraping.

### 3. Team ID Discovery
- How do users find their "Team ID"? Can we provide a search or discovery mechanism for teams themselves?

## Initial Findings

### 1. URL Patterns (Modern Team Manager)
- **Team Page**: `https://web.gc.com/teams/[team-id]`
- **Schedule Page**: `https://web.gc.com/teams/[team-id]/schedule`
- **Team ID**: Alphanumeric string (e.g., `0841ffoRzdl7`).

### 2. iCal Sync (High Reliability)
- GameChanger provides an iCal (`.ics`) link for team schedules.
- **Format**: Often a `webcal://` or `https://` link pointing to an `.ics` file.
- **Pros**: Structured data, includes start times, locations, and opponent names.
- **Cons**: Requires the user to find and provide the link (usually found in App Settings > Schedule Sync).

### 3. Web Interception (Low Reliability but Automatic)
- The web portal likely uses an internal API (e.g., `api.gc.com` or internal GraphQL/REST calls).
- **Strategy**: Navigate to `web.gc.com/teams/[id]/schedule` and intercept network traffic.
- **Goal**: Find the JSON response containing the list of games. Each game will have an `id` that can be used to construct the game URL: `https://web.gc.com/games/[game-id]`.

## Proposed Implementation (Brainstorming)
- **Command**: `gc-ingest discover [TEAM_ID_OR_URL]`
- **Approach A (Playwright)**:
    1. Open the team schedule page.
    2. Intercept network requests.
    3. Look for "schedule" or "events" JSON payloads.
    4. Extract game IDs and metadata (date, opponent).
- **Approach B (iCal)**:
    1. Provide a utility to parse an `.ics` URL.
    2. Convert to a list of game objects.
- **Combined**: `gc-ingest discover` tries Playwright first, but allows `--ics [URL]` as an override.
