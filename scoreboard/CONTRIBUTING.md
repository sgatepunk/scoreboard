# Contributing to GameChanger Ingester

First off, thank you for considering contributing to GameChanger Ingester! It's people like you that make the tool better for everyone.

## Development Setup

### 1. Prerequisites
- Python 3.10 or higher.
- [Poetry](https://python-poetry.org/docs/#installation) for dependency management.

### 2. Install Dependencies
```bash
git clone https://github.com/your-repo/gc-ingester.git
cd gc-ingester
poetry install
```

### 3. Setup Playwright
```bash
poetry run gc-ingest setup
```

## Workflow

### Running the CLI
```bash
poetry run gc-ingest --help
```

### Running Tests
We use `pytest` for testing. Please ensure all tests pass before submitting a pull request.
```bash
poetry run pytest
```
To check coverage:
```bash
poetry run pytest --cov=gc_ingester
```

### Coding Standards
- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) style guidelines.
- Use type hints for all function signatures.
- Add docstrings to all new modules, classes, and functions.
- Ensure all new features are accompanied by tests.

## Submitting Changes
1. Fork the repository.
2. Create a new branch for your feature or bugfix.
3. Commit your changes with clear, descriptive messages.
4. Push to your fork and submit a Pull Request.

## Architecture Overview
The project is divided into several layers:
- **Interceptor**: Uses Playwright to navigate GameChanger and capture raw JSON API responses.
- **Storage**: Manages the local file system where raw JSON is saved.
- **Models**: Pydantic models that define our internal representation of games, teams, and events.
- **Parsers**: Logic to convert raw JSON into the structured internal models.
- **Web**: A FastAPI dashboard to visualize and serve the ingested data.
