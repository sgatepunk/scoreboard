# Phase 5-01 Plan: Testing Infrastructure & Unit Tests

## Goal
Establish a testing framework and implement unit tests for models and parsers.

## Tasks
1. [ ] **Setup Testing Framework**:
    - Add `pytest`, `pytest-mock`, and `httpx` to `pyproject.toml`.
    - Create `tests/` directory and `conftest.py`.
2. [ ] **Implement Model Tests**:
    - Create `tests/test_models.py`.
    - Test `Game`, `Team`, and `Event` models with sample data.
3. [ ] **Implement Parser Tests**:
    - Create `tests/test_parsers.py`.
    - Test transformers with valid and invalid data.
4. [ ] **Implement Utility Tests**:
    - Create `tests/test_utils.py`.
    - Test `extract_metadata` from `interceptor.py`.
5. [ ] **Implement DataLoader Tests**:
    - Create `tests/test_data_loader.py`.
    - Use `pytest` fixtures to mock the filesystem and test `DataLoader` methods.

## Verification
- Run `pytest` and ensure all tests pass.
- Check test coverage (optional but recommended).
