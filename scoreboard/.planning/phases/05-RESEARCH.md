# Phase 5 Research: Testing & Validation

## Current State
- No automated tests exist in the project.
- No testing framework is configured in `pyproject.toml`.
- Codebase consists of Pydantic models, data transformers, a FastAPI dashboard, and a Playwright-based interceptor.

## Areas for Testing

### 1. Pydantic Models (`src/gc_ingester/models/`)
- **Goal**: Ensure that raw JSON from GameChanger is correctly mapped to internal models.
- **Strategy**: Unit tests with sample JSON payloads. Test field aliasing (e.g., `startTime` -> `start_time`) and optional fields.

### 2. Transformers (`src/gc_ingester/parsers/transformer.py`)
- **Goal**: Verify that the transformation logic works as expected.
- **Strategy**: Unit tests for `GameTransformer`, `TeamTransformer`, and `EventTransformer`.

### 3. Data Loader (`src/gc_ingester/web/data_loader.py`)
- **Goal**: Ensure data is correctly retrieved from the local filesystem.
- **Strategy**: Unit tests using a mocked filesystem (or temporary directories). Test "latest file" logic and error handling for missing data.

### 4. API Endpoints (`src/gc_ingester/web/app.py`)
- **Goal**: Ensure the web interface and JSON API return correct data and status codes.
- **Strategy**: Integration tests using FastAPI's `TestClient`. Mock the `DataLoader` to isolate API logic.

### 5. Utility Functions (`src/gc_ingester/interceptor.py`)
- **Goal**: Verify helper functions like `extract_metadata`.
- **Strategy**: Simple unit tests.

### 6. Interceptor (Optional/Integration)
- **Goal**: Verify the browser automation.
- **Strategy**: This is harder to test in CI but could be done with a mock server if needed. For now, focus on units.

## Tooling
- **pytest**: Standard Python testing framework.
- **pytest-mock**: For mocking dependencies.
- **httpx**: For testing FastAPI endpoints (required by `TestClient`).
- **pyfakefs** (Optional): For mocking the filesystem in `DataLoader` tests.
