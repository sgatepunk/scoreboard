# Phase 6 Research: Documentation

## Current State
- `README.md`: Basic overview, installation, and usage instructions. Good for a quick start but lacks depth.
- `STATE.md`, `ROADMAP.md`, etc.: Internal planning docs, not suitable for end-users or external developers.
- No `docs/` directory.
- No auto-generated API documentation (though FastAPI provides `/docs` and `/redoc` by default).

## Documentation Gaps

### 1. User Guide
- **Discovery**: Detailed explanation of how to find team IDs and URLs.
- **Interception**: What to expect when the browser opens, how to handle manual login if needed.
- **Serving**: How to use the dashboard and what the different badges (e.g., LIVE) mean.
- **Troubleshooting**: Common errors (Playwright not installed, network issues).

### 2. Developer Guide
- **Architecture**: Deep dive into the Interceptor -> Storage -> Parser -> Model flow.
- **Contributing**: How to set up the dev environment, run tests, and add new models.
- **Data Schema**: Documentation of the internal models and how they map to GC's raw JSON.

### 3. API Documentation
- **FastAPI**: Ensure all endpoints are well-documented with descriptions and example responses.
- **CLI**: Comprehensive list of commands and their arguments.

### 4. Examples
- Example output for CSV/JSON exports.
- Sample CLI workflows.

## Proposed Strategy
- Create a `docs/` directory for long-form documentation.
- Enhance `README.md` to be a better "front door."
- Add docstrings to core modules to support `pydoc` or `mkdocs`.
- Create a `CONTRIBUTING.md` file.
