import re
import time
from typing import List, Dict, Any
from playwright.sync_api import sync_playwright, Response
from gc_ingester.utils.storage import save_raw_json

def discover_games(team_url: str, headless: bool = True, timeout: int = 30000, retries: int = 2) -> List[Dict[str, Any]]:
    """
    Navigates to a team's schedule page and extracts game IDs and metadata.
    Includes simple retry logic for transient failures.
    """
    discovered_games: List[Dict[str, Any]] = []
    attempt = 0
    success = False

    while attempt <= retries and not success:
        if attempt > 0:
            print(f"Retry attempt {attempt}/{retries} for discovery at: {team_url}")
            time.sleep(2 * attempt)

        def handle_response(response: Response):
            # Look for the schedule/events API response
            if "api.team-manager.gc.com" in response.url:
                if "application/json" in response.headers.get("content-type", ""):
                    try:
                        data = response.json()
                        # Look for anything that looks like a list of events/games
                        if any(x in response.url for x in ["/events", "/schedule", "/games"]):
                            save_raw_json(data, "discovery", "schedule")

                            # Parsing logic based on observed GC API structure
                            events = data if isinstance(data, list) else data.get("events", [])
                            for event in events:
                                game_obj = event.get("game", event) if isinstance(event, dict) else {}
                                game_id = game_obj.get("id")
                                
                                if game_id:
                                    opponent = game_obj.get("opponentName") or game_obj.get("opponent_name")
                                    if not opponent and "opponent_team" in game_obj:
                                        opponent = game_obj["opponent_team"].get("name")
                                    
                                    game_info = {
                                        "game_id": game_id,
                                        "date": game_obj.get("startTime") or game_obj.get("start_ts") or game_obj.get("start_time"),
                                        "opponent": opponent or "Unknown Opponent",
                                        "status": game_obj.get("status") or game_obj.get("game_status") or "scheduled",
                                        "url": f"https://web.gc.com/games/{game_id}"
                                    }
                                    if not any(g["game_id"] == game_id for g in discovered_games):
                                        discovered_games.append(game_info)
                    except Exception as e:
                        print(f"Failed to parse schedule JSON: {e}")

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=headless)
                context = browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
                )
                page = context.new_page()
                
                target_url = team_url
                if "/schedule" not in team_url:
                    target_url = team_url.rstrip("/") + "/schedule"

                page.on("response", handle_response)
                
                try:
                    print(f"Discovering games at: {target_url} (Attempt {attempt + 1})")
                    page.goto(target_url, wait_until="networkidle", timeout=timeout)
                    time.sleep(3) # Wait for async data
                    
                    # Fallback: Scrape DOM if no JSON intercepted or if list is empty
                    if not discovered_games:
                        print("No JSON schedule intercepted. Attempting DOM scraping...")
                        links = page.query_selector_all("a[href*='/games/']")
                        for link in links:
                            href = link.get_attribute("href") or ""
                            print(f"DEBUG: Found link href: {href}")
                            match = re.search(r'/games/([^/]+)', href)
                            if match:
                                gid = match.group(1)
                                if not any(g['game_id'] == gid for g in discovered_games):
                                    discovered_games.append({
                                        "game_id": gid,
                                        "url": f"https://web.gc.com/games/{gid}",
                                        "status": "unknown (scraped)"
                                    })
                    
                    if discovered_games:
                        success = True
                except Exception as e:
                    print(f"Discovery navigation error on attempt {attempt + 1}: {e}")
                finally:
                    browser.close()
        except Exception as e:
            print(f"Browser/Playwright error on attempt {attempt + 1}: {e}")
            
        attempt += 1

    return discovered_games
