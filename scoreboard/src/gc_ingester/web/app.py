from fastapi import FastAPI, Request, HTTPException
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from pathlib import Path
from .data_loader import DataLoader

app = FastAPI(title="GameChanger Ingester Dashboard")

# Setup templates
BASE_DIR = Path(__file__).resolve().parent
templates = Jinja2Templates(directory=str(BASE_DIR / "templates"))

loader = DataLoader()

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    teams = loader.list_teams()
    # Fallback if no teams directory exists yet
    if not teams:
        # Try to extract from discovery as a backup
        schedule = loader.get_team_schedule("any")
        if schedule:
            teams = [{"id": "discovered", "name": "Discovered Team"}]
            
    return templates.TemplateResponse(
        request=request, name="index.html", context={"teams": teams}
    )

@app.get("/team/{team_id}", response_class=HTMLResponse)
async def team_detail(request: Request, team_id: str):
    schedule = loader.get_team_schedule(team_id)
    # Filter schedule for this team if necessary (currently returns all)
    return templates.TemplateResponse(
        request=request, name="team.html", context={"team_id": team_id, "schedule": schedule}
    )

@app.get("/game/{game_id}", response_class=HTMLResponse)
async def game_detail(request: Request, game_id: str):
    game = loader.get_game_details(game_id)
    if not game:
        # Try to find game in schedule
        schedule = loader.get_team_schedule("any")
        game = next((g for g in schedule if g.get("id") == game_id or g.get("game_id") == game_id), None)
        
    if not game:
        raise HTTPException(status_code=404, detail="Game not found")
        
    return templates.TemplateResponse(
        request=request, name="game.html", context={"game": game}
    )

# --- API Endpoints ---

@app.get("/api/teams")
async def api_list_teams():
    """Returns a list of all discovered teams."""
    return loader.list_teams()

@app.get("/api/teams/{team_id}/schedule")
async def api_team_schedule(team_id: str):
    """Returns the latest schedule/discovery data for a team."""
    schedule = loader.get_team_schedule(team_id)
    if not schedule:
        raise HTTPException(status_code=404, detail="Schedule not found")
    return schedule

@app.get("/api/games/{game_id}")
async def api_game_details(game_id: str):
    """Returns the latest captured data for a specific game."""
    game = loader.get_game_details(game_id)
    if not game:
        # Check if it exists in discovery as a fallback
        schedule = loader.get_team_schedule("any")
        game = next((g for g in schedule if g.get("id") == game_id or g.get("game_id") == game_id), None)
    
    if not game:
        raise HTTPException(status_code=404, detail="Game data not found")
    return game
