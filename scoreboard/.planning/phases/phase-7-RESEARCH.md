# Phase 7 Research: CI/CD Documentation Deployment

## Goal
Automate the generation and deployment of project documentation to GitHub Pages whenever changes are pushed to the main branch.

## Research Areas

### 1. Documentation Generators
Since our documentation is already in Markdown (`docs/*.md`), we have several options:
- **MkDocs**: Fast, simple, and specifically designed for Markdown.
- **Material for MkDocs**: A highly popular theme for MkDocs with excellent search and mobile support.
- **Sphinx**: The Python standard, but primarily uses reStructuredText (can use Markdown via MyST).
- **GitHub Pages (Native Jekyll)**: Works out of the box with Markdown files in the root or `docs/` folder.

**Preliminary Recommendation**: **MkDocs with the Material theme**. It's modern, easy to configure via a `mkdocs.yml`, and fits perfectly with the existing Markdown-first approach.

### 2. Deployment Strategy
- **Platform**: GitHub Pages.
- **Automation**: GitHub Actions.
- **Flow**:
    1. Trigger on push to `main` (or when a release is created).
    2. Checkout code.
    3. Setup Python.
    4. Install `mkdocs` and dependencies.
    5. Build documentation (`mkdocs build`).
    6. Deploy to `gh-pages` branch using a standard action like `peaceiris/actions-gh-pages`.

### 3. CI for Code Quality
While we are setting up CI for docs, it's a good time to also add:
- **Linting**: Ruff or Flake8.
- **Testing**: Run `pytest` on push/PR.
- **Type Checking**: `mypy`.

### 4. Implementation Steps
1. Add `mkdocs` and `mkdocs-material` to dev dependencies.
2. Create `mkdocs.yml` configuration.
3. Organize `docs/` (maybe add an `index.md` as a copy of or link to `README.md`).
4. Create `.github/workflows/docs.yml`.
5. Create `.github/workflows/ci.yml` (for tests).

## Next Steps
- [ ] Confirm tool selection (MkDocs vs others).
- [ ] Draft `mkdocs.yml`.
- [ ] Draft GitHub Action workflows.
