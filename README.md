# Playwright UI Automation Framework

![UI Tests](https://github.com/Tomeszx/test_with_playwright/actions/workflows/tests.yml/badge.svg)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue.svg)
![Playwright](https://img.shields.io/badge/playwright-pytest-green.svg)
![Ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)

A clean, maintainable Python UI test automation framework built with **Playwright**, **pytest**, **Allure**, and **uv**. It implements a layered **Page Object Model (POM)** with reusable element wrappers, accessible locators, automatic failure diagnostics (full-page screenshots + Playwright Traces), and cross-browser CI execution.

## Key Engineering Highlights

- **Strict Page Object Separation:** Each page (`LoginPage`, `LoggedInPage`) encapsulates its own locators, business actions (`login_as`, `logout`), and domain assertions, keeping test files clean and declarative.
- **Accessible-First Locators:** Prioritizes `get_by_role()` and `get_by_label()` over brittle CSS/XPath chains, paired with Playwright's auto-retrying `expect()` assertions (zero hardcoded sleeps).
- **Observability & Triage:** Failed tests automatically capture full-page screenshots and interactive Playwright Trace archives (`*-trace.zip`), attaching both directly to **Allure** reports with `@allure.step` breadcrumbs (without leaking sensitive passwords in step logs).
- **Single-Source Tooling:** Configured exclusively via `pyproject.toml` using **uv** for dependency management and **Ruff** for linting and formatting checks.
- **Matrix CI Pipeline:** GitHub Actions runs static code checks (`ruff check` + `ruff format --check`) followed by parallel cross-browser test runs (`chromium`, `firefox`) and uploads diagnostic artifacts on failure.

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml              # Lint + Cross-browser CI pipeline
├── model/
│   └── elements/                  # Reusable typed wrappers around Playwright Locators
│       ├── base_element.py
│       ├── button.py
│       ├── element.py
│       └── input.py
├── page_objects/
│   ├── base_page.py               # Shared navigation & Allure step helpers
│   ├── login_page.py              # Login form interactions & error assertions
│   └── logged_in_page.py          # Post-login dashboard & logout actions
├── tests/
│   ├── conftest.py                # Fixtures, CLI compatibility & failure artifact hooks
│   └── test_login_pytest.py       # Authentication test scenarios
├── .gitignore
├── pyproject.toml                 # Dependencies, pytest & Ruff configuration
└── README.md
```

## Quick Start

### Prerequisites
- Python 3.12+
- [uv](https://docs.astral.sh/uv/) (`pip install uv` or `brew install uv`)

### Installation

```bash
git clone https://github.com/Tomeszx/test_with_playwright.git
cd test_with_playwright
uv lock
uv sync
uv run playwright install --with-deps chromium
```

## Running Tests, Linting & Formatting

```bash
# Run full test suite (headless by default)
uv run pytest

# Run in headed mode (using pytest-playwright CLI flag or HEADLESS=false)
uv run pytest --headed

# Run across multiple browsers
uv run pytest --browser chromium --browser firefox

# Run smoke or regression subsets
uv run pytest -m smoke
uv run pytest -m regression

# Run linter and formatting check
uv run ruff check .
uv run ruff format --check .
```

## Reports & Failure Debugging

### Allure Report
Allure step logs and failure attachments are written to `allure-results/`:

```bash
allure serve allure-results
```

### Playwright Trace Viewer
When a test fails during setup or execution, a trace archive is saved to `artifacts/`. The filename uses a sanitized node ID where non-alphanumeric characters (such as `/`, `:`, `[`, `]`) are replaced with `_`:

```bash
uv run playwright show-trace artifacts/<sanitized-node-id>-trace.zip
```
