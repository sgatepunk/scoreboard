# Phase 3-04 Research: Packaging

## Objective
Package the `gc-ingester` tool for easy installation and distribution.

## Key Considerations

### 1. Resource Inclusion
The web dashboard relies on Jinja2 templates located in `src/gc_ingester/web/templates/`. These must be included in the distributed package (wheel/sdist).
- **Poetry**: We can use the `include` field in the `[tool.poetry]` section to ensure these files are bundled.

### 2. Entry Points
The `gc-ingest` script is already defined in `[project.scripts]`. We should verify it works correctly when the package is installed in a fresh environment.

### 3. README and Metadata
A professional package should have a `README.md` and basic metadata (license, repository URL, etc.).

### 4. Playwright Post-Install
Playwright requires browser binaries to be installed (`playwright install`). We should document this or provide a helper command.

## Proposed Changes

### pyproject.toml
- Add metadata: `license`, `readme`, `repository`.
- Configure `include` for templates.

### README.md
- Create a comprehensive `README.md` with installation and usage instructions.

### Helper Command
- Add a `gc-ingest install-browsers` command to wrap `playwright install chromium`.

## Implementation Tasks
- [ ] Update `pyproject.toml` with metadata and resource inclusion.
- [ ] Create `README.md`.
- [ ] Add `install-browsers` command to CLI.
- [ ] Verify local installation with `pip install .`.
