import re
import time
from playwright.sync_api import sync_playwright, Response
from gc_ingester.utils.storage import save_raw_json

def extract_metadata(url: str):
    """
    Extracts category and entity_id from GameChanger API URLs.
    Example: https://api.team-manager.gc.com/games/123-abc/stats
    """
    # Simple regex to find common patterns
    # Matches /games/{id}, /teams/{id}, etc.
    match = re.search(r'/(games|teams|players)/([^/?]+)', url)
    if match:
        return match.group(1), match.group(2)
    return "general", "unknown"

def run_interceptor(url: str, headless: bool = True, timeout: int = 30000, retries: int = 2):
    """
    Launches a browser, navigates to the URL, and intercepts JSON responses from GC APIs.
    Includes simple retry logic for transient failures.
    """
    attempt = 0
    success = False
    
    while attempt <= retries and not success:
        if attempt > 0:
            print(f"Retry attempt {attempt}/{retries} for: {url}")
            # Optional: add a small delay before retry
            time.sleep(2 * attempt)

        print(f"Starting interception on: {url} (Attempt {attempt + 1})")
        
        def handle_response(response: Response):
            content_type = response.headers.get("content-type", "")
            # DIAGNOSTIC: Log all JSON responses
            if "application/json" in content_type:
                print(f"DEBUG: JSON Response from: {response.url}")

            # We only care about GC API responses that are JSON
            if any(x in response.url for x in ["api.team-manager.gc.com", "api.gc.com", "web.gc.com"]):
                if "application/json" in content_type:
                    try:
                        data = response.json()
                        category, entity_id = extract_metadata(response.url)
                        path = save_raw_json(data, category, entity_id)
                        print(f"Captured: {response.url} -> {path}")
                    except Exception as e:
                        print(f"Failed to capture {response.url}: {e}")

        try:
            with sync_playwright() as p:
                browser = p.chromium.launch(headless=headless)
                context = browser.new_context(
                    user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
                )
                page = context.new_page()
                
                # Register response handler
                page.on("response", handle_response)
                
                try:
                    page.goto(url, wait_until="networkidle", timeout=timeout)
                    # Give it a few extra seconds to capture late-loading data
                    time.sleep(5)
                    
                    print(f"DEBUG: Final URL after navigation: {page.url}")
                    
                    # DIAGNOSTIC: Dump HTML
                    html = page.content()
                    with open("debug_page.html", "w", encoding="utf-8") as f:
                        f.write(html)
                    print("DEBUG: Page content dumped to debug_page.html")
                    
                    success = True # Navigation succeeded
                except Exception as e:
                    print(f"Navigation error on attempt {attempt + 1}: {e}")
                finally:
                    browser.close()
        except Exception as e:
            print(f"Browser/Playwright error on attempt {attempt + 1}: {e}")
        
        attempt += 1
    
    if not success:
        print(f"Failed to complete interception for {url} after {retries + 1} attempts.")
    
    print("Interception session finished.")
    return success
