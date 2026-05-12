import sys
import typer
from typing import Optional
from pathlib import Path
from playwright.sync_api import sync_playwright
from rich.console import Console
from rich.table import Table
from gc_ingester.interceptor import run_interceptor
from gc_ingester.discovery import discover_games

app = typer.Typer(help="GameChanger Ingester CLI")
console = Console()

@app.command()
def setup():
    """
    Install necessary dependencies (e.g., Playwright browser binaries).
    """
    import subprocess
    console.print("[bold blue]Installing Playwright browser binaries...[/bold blue]")
    try:
        subprocess.run([sys.executable, "-m", "playwright", "install", "chromium"], check=True)
        console.print("[bold green]Setup complete![/bold green]")
    except Exception as e:
        console.print(f"[bold red]Setup failed: {e}[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def smoke_test():
    """
    Runs a simple playwright test to ensure everything is working.
    """
    console.print("[bold blue]Starting Playwright smoke test...[/bold blue]")
    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            page = browser.new_page()
            page.goto("https://example.com")
            title = page.title()
            console.print(f"Page title: {title}")
            browser.close()
        
        if "Example Domain" in title:
            console.print("[bold green]Smoke test passed![/bold green]")
        else:
            console.print(f"[bold red]Smoke test failed. Unexpected title: {title}[/bold red]")
            raise typer.Exit(code=1)
    except Exception as e:
        console.print(f"[bold red]Smoke test failed with error: {e}[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def capture(
    url: str = typer.Argument(..., help="The URL to navigate to"),
    headless: bool = typer.Option(True, "--headless/--no-headless", help="Run browser in headless mode"),
    timeout: int = typer.Option(30000, help="Navigation timeout in milliseconds"),
    retries: int = typer.Option(2, help="Number of retry attempts for transient failures"),
):
    """
    Capture JSON data from a URL.
    """
    console.print(f"[bold blue]Starting capture for:[/bold blue] {url}")
    success = run_interceptor(url, headless=headless, timeout=timeout, retries=retries)
    if success:
        console.print("[bold green]Interception session finished successfully.[/bold green]")
    else:
        console.print("[bold red]Interception session failed after all retries.[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def discover(
    url: str = typer.Argument(..., help="The Team URL to discover games from"),
    headless: bool = typer.Option(True, "--headless/--no-headless", help="Run browser in headless mode"),
    capture_all: bool = typer.Option(False, "--capture-all", help="Automatically run 'capture' for all discovered games"),
    retries: int = typer.Option(2, help="Number of retry attempts for transient failures"),
    timeout: int = typer.Option(30000, help="Navigation timeout in milliseconds"),
):
    """
    Discover all games for a given team.
    """
    console.print(f"[bold blue]Discovering games for team:[/bold blue] {url}")
    games = discover_games(url, headless=headless, retries=retries, timeout=timeout)
    
    if not games:
        console.print("[bold yellow]No games discovered.[/bold yellow]")
        return

    table = Table(title=f"Discovered Games for {url}")
    table.add_column("Date", style="cyan")
    table.add_column("Opponent", style="magenta")
    table.add_column("Status", style="green")
    table.add_column("Game ID", style="blue")

    for game in games:
        table.add_row(
            game.get("date", "N/A"),
            game.get("opponent", "N/A"),
            game.get("status", "N/A"),
            game.get("game_id", "N/A")
        )

    console.print(table)

    if capture_all:
        console.print(f"\n[bold green]Starting batch capture for {len(games)} games...[/bold green]")
        results = {"success": 0, "failure": 0}
        
        for game in games:
            game_url = game["url"]
            console.print(f"\n[bold blue]>>> Capturing:[/bold blue] {game['opponent']} ({game['game_id']})")
            success = run_interceptor(game_url, headless=headless, retries=retries, timeout=timeout)
            
            if success:
                results["success"] += 1
            else:
                results["failure"] += 1
                console.print(f"[bold red]Failed to capture game: {game['game_id']}[/bold red]")
        
        console.print("\n[bold green]Batch capture complete![/bold green]")
        summary_table = Table(title="Batch Capture Summary")
        summary_table.add_column("Status", style="bold")
        summary_table.add_column("Count", justify="right")
        summary_table.add_row("Succeeded", str(results["success"]), style="green")
        summary_table.add_row("Failed", str(results["failure"]), style="red" if results["failure"] > 0 else "white")
        console.print(summary_table)

@app.command()
def serve(
    host: str = typer.Option("127.0.0.1", help="Host to bind the server to"),
    port: int = typer.Option(8000, help="Port to bind the server to"),
    reload: bool = typer.Option(False, "--reload", help="Enable auto-reload (useful for development)"),
):
    """
    Start the web dashboard to visualize ingested data.
    """
    import uvicorn
    console.print(f"[bold green]Starting Dashboard at http://{host}:{port}[/bold green]")
    uvicorn.run("gc_ingester.web.app:app", host=host, port=port, reload=reload)

@app.command()
def parse(
    file_path: Path = typer.Argument(..., help="Path to the raw JSON file to parse"),
    format: str = typer.Option("json", "--format", "-f", help="Output format (json or csv)"),
    output: Optional[Path] = typer.Option(None, "--output", "-o", help="Output file path"),
):
    """
    Parse a raw JSON file and export to structured format.
    """
    from gc_ingester.parsers.factory import ParserFactory
    from gc_ingester.exporters.json_exporter import export_to_json
    from gc_ingester.exporters.csv_exporter import export_to_csv

    if not file_path.exists():
        console.print(f"[bold red]Error:[/bold red] File not found: {file_path}")
        raise typer.Exit(code=1)

    try:
        console.print(f"[bold blue]Parsing file:[/bold blue] {file_path}")
        model = ParserFactory.parse_file(file_path)
        
        # Determine output path if not provided
        if not output:
            output = file_path.with_suffix(f".parsed.{format}")
        
        if format.lower() == "json":
            export_to_json(model, output)
        elif format.lower() == "csv":
            export_to_csv(model, output)
        else:
            console.print(f"[bold red]Error:[/bold red] Unsupported format: {format}")
            raise typer.Exit(code=1)

        console.print(f"[bold green]Successfully exported to:[/bold green] {output}")
    except Exception as e:
        console.print(f"[bold red]Failed to parse and export:[/bold red] {e}")
        raise typer.Exit(code=1)

def main():
    app()

if __name__ == "__main__":
    main()
