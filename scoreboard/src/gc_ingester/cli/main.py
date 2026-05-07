import sys
import typer
from typing import Optional
from pathlib import Path
from playwright.sync_api import sync_playwright
from rich.console import Console
from gc_ingester.interceptor import run_interceptor

app = typer.Typer(help="GameChanger Ingester CLI")
console = Console()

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
):
    """
    Capture JSON data from a URL.
    """
    console.print(f"[bold blue]Starting capture for:[/bold blue] {url}")
    run_interceptor(url, headless=headless, timeout=timeout)
    console.print("[bold green]Interception session finished.[/bold green]")

@app.command()
def parse(
    file_path: Path = typer.Argument(..., help="Path to the raw JSON file to parse"),
    format: str = typer.Option("json", "--format", "-f", help="Output format (json or csv)"),
):
    """
    Parse a raw JSON file and export to structured format.
    """
    console.print(f"[bold blue]Parsing file:[/bold blue] {file_path}")
    console.print(f"[yellow]Format {format} implementation coming in Task 2[/yellow]")

def main():
    app()

if __name__ == "__main__":
    main()
