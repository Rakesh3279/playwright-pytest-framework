# Playwright + Pytest Test Framework

End-to-end test framework built with [Playwright for Python](https://playwright.dev/python/) and [pytest](https://docs.pytest.org/). Targets [automationexercise.com](https://automationexercise.com) and demonstrates:

- Page Object Model (POM) for UI tests
- REST API testing via Playwright's `APIRequestContext`
- Visual regression tests with `expect(page).to_have_screenshot()`
- Accessibility checks with `axe-playwright-python`
- Multi-environment config (dev / staging / prod) via YAML + `.env`
- Data-driven tests with `pytest.mark.parametrize` and `faker`
- HTML reports (`pytest-html`) and parallel execution (`pytest-xdist`)
- GitHub Actions CI with artifact upload on failure

## Structure

```
playwright-pytest-framework/
├── config/                    # Environment configs
│   ├── config.py              # Loader (YAML + .env)
│   ├── dev.yaml
│   ├── staging.yaml
│   └── prod.yaml
├── src/
│   ├── pages/                 # POM: one class per page
│   │   ├── base_page.py
│   │   ├── home_page.py
│   │   ├── login_page.py
│   │   ├── products_page.py
│   │   └── cart_page.py
│   ├── api/                   # API clients
│   │   ├── base_api.py
│   │   ├── products_api.py
│   │   └── users_api.py
│   └── utils/
│       ├── data_factory.py    # Faker-based user data
│       └── logger.py
├── tests/
│   ├── conftest.py            # Shared fixtures
│   ├── ui/                    # UI tests
│   ├── api/                   # API tests
│   ├── visual/                # Snapshot tests
│   └── a11y/                  # Accessibility tests
├── data/                      # Static test data (JSON)
├── .github/workflows/tests.yml # CI pipeline
├── pytest.ini                 # Markers + addopts
├── requirements.txt
├── Makefile                   # Convenience commands
├── .env.example
└── README.md
```

## Setup

Requires Python 3.11+.

```bash
# 1. Clone
git clone https://github.com/Rakesh3279/playwright-pytest-framework.git
cd playwright-pytest-framework

# 2. Virtual env
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate

# 3. Install dependencies
make install
make browsers                  # or: playwright install --with-deps chromium

# 4. Configure environment
cp .env.example .env
# edit .env to set ENV=dev (or staging/prod) and any test creds
```

## Running tests

```bash
make test              # entire suite
make test-smoke        # only @pytest.mark.smoke
make test-regression   # only @pytest.mark.regression
make test-ui           # UI only
make test-api          # API only
make test-visual       # visual regression
make test-a11y         # accessibility
make parallel          # run in parallel with pytest-xdist
```

Or use pytest directly:
```bash
pytest -m "ui and smoke"
pytest tests/api/ -v
pytest tests/ui/test_login.py::test_login_page_loads
ENV=staging pytest -m smoke
```

## Reports

Every run writes `reports/report.html` (open with `make report`). On CI, this file — plus Playwright traces on failure — is uploaded as a build artifact.

To view a Playwright trace locally:
```bash
playwright show-trace test-results/<test-name>/trace.zip
```

## Visual regression

First run generates baseline snapshots. Update them intentionally with:
```bash
make update-snapshots
```
Commit the updated `__snapshots__/` folder alongside the change that caused it.

## Configuration

Runtime config is picked from `config/<ENV>.yaml`, where `ENV` is set in `.env` (default `dev`). Override at the CLI:
```bash
ENV=prod pytest -m smoke
BASE_URL=https://custom.example.com pytest -m smoke
```

Secrets (credentials, tokens) go in `.env` and are read via `os.getenv` in `config.py`. Never commit `.env` — `.gitignore` excludes it.

## Adding a new page

1. Create `src/pages/<name>_page.py` inheriting from `BasePage`
2. Register it as a fixture in `tests/conftest.py`
3. Import + use in `tests/ui/test_<name>.py`

## Adding a new API endpoint

1. Add a method to the relevant `src/api/*.py` client (or create a new one)
2. Register a fixture in `tests/conftest.py` if new
3. Write assertions in `tests/api/test_<name>.py`

## CI

`.github/workflows/tests.yml`:
- **Smoke** runs on every push to `main` and every PR
- **Regression** (UI + API + a11y) runs on PRs and manual dispatch
- Artifacts (HTML report + failure traces) uploaded and retained 14 days

## Markers

```
@pytest.mark.smoke        # quick sanity, ~seconds
@pytest.mark.regression   # full coverage
@pytest.mark.ui           # browser-driven
@pytest.mark.api          # REST only
@pytest.mark.visual       # screenshot diffs
@pytest.mark.a11y         # accessibility
@pytest.mark.slow         # >10s
```