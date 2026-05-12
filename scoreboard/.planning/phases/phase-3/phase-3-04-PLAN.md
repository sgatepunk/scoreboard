# Plan: Phase 3-04 - Packaging

## Objective
Finalize the project by packaging it for distribution and providing clear installation instructions.

## Implementation Steps

### 1. Enhance CLI with Setup Helper
- Add `setup` or `install-browsers` command to `src/gc_ingester/cli/main.py`.
- This command will run `playwright install chromium` to simplify the post-installation process for users.

### 2. Update `pyproject.toml`
- Add `readme = "README.md"` to the `[project]` section.
- Add metadata like `license = "MIT"` (or as appropriate) and `repository`.
- Add `include = ["src/gc_ingester/web/templates/*.html"]` to the `[tool.poetry]` section to ensure templates are packaged.

### 3. Create `README.md`
- Provide a clear project description.
- Include installation steps (`pip install .` followed by `gc-ingest install-browsers`).
- Document key commands: `discover`, `capture`, `parse`, and `serve`.

### 4. Verification
- Run `poetry build` to ensure the package can be built without errors.
- (Optional) Attempt a local install in a temporary virtualenv to verify the entry point.

## Verification & Testing
- Inspect the generated `.whl` file to ensure `templates/` are included.
- Verify that `gc-ingest --help` works after building.
