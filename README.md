# Playwright UI Automation Framework

A Python-based UI test automation project using **Playwright**, **pytest**, and the **Page Object Model (POM)**. The current suite verifies the login flow of the public [Practice Test Automation](https://practicetestautomation.com/practice-test-login/) demo application.

The repository is intended as a practical QA Automation portfolio project: tests are written in Python, browser interactions use Playwright's synchronous API, and failures produce diagnostic artifacts for investigation.

## Test coverage

- Successful login with valid practice credentials
- Login with an invalid password
- Login with an unknown username
- Login with a missing username
- Parameterized invalid credential combinations

## Technology stack

| Tool | Purpose |
|---|---|
| Python 3.13+ | Test implementation |
| Playwright | Browser automation and web assertions |
| pytest | Test runner, fixtures, and parametrization |
| pytest-playwright | Browser and page fixtures |
| Allure Pytest | Structured test results and attachments |
| uv | Python dependency and environment management |
| GitHub Actions | CI execution on pushes and pull requests |

## Project structure

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml          # CI workflow
├── model/
│   └── elements/              # Reusable wrappers around Playwright locators
├── page_objects/
│   ├── base_page.py           # Shared page behavior
│   └── login_page.py          # Login page and its user actions
├── tests/
│   ├── conftest.py            # Fixtures and failure artifact collection
│   └── test_login_pytest.py   # Login scenarios
├── .gitignore
├── pyproject.toml              # Dependencies and pytest configuration
└── README.md
```

## Prerequisites

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- Git

Install uv if needed:

```bash
pip install uv
```

## Installation

```bash
git clone https://github.com/Tomeszx/test_with_playwright.git
cd test_with_playwright
uv sync
uv run playwright install chromium
```

On Linux machines, install the browser's system dependencies as well:

```bash
uv run playwright install --with-deps chromium
```

`uv sync` resolves the dependencies from `pyproject.toml` and creates or updates `uv.lock`. Commit the generated lockfile when dependency versions have been resolved in your development environment so that future installations can be reproduced.

## Running tests

Run the complete suite:

```bash
uv run pytest
```

Run with verbose output:

```bash
uv run pytest -v
```

Run a specific test module:

```bash
uv run pytest tests/test_login_pytest.py
```

Run tests matching part of a test name:

```bash
uv run pytest -k successful_login
```

Run only smoke tests:

```bash
uv run pytest -m smoke
```

Run the regression suite:

```bash
uv run pytest -m regression
```

## Configuration

The target application can be changed with `BASE_URL`. The default is `https://practicetestautomation.com`.

```bash
BASE_URL=https://practicetestautomation.com uv run pytest
```

The browser runs headlessly by default. To run it with a visible browser window:

```bash
HEADLESS=false uv run pytest
```

## Reports and debugging failed tests

### Allure report

The Allure Pytest plugin writes raw results to `allure-results/` on every run. Failed tests also include screenshot and Playwright trace attachments.

If the [Allure command-line tool](https://allurereport.org/docs/install/) is installed, generate and open the HTML report:

```bash
allure generate allure-results --clean -o allure-report
allure open allure-report
```

Alternatively, use:

```bash
allure serve allure-results
```

The Allure CLI is a separate tool; installing the Python dependency alone does not install the CLI.

### Screenshots and traces

When a test fails during its call phase, the framework attempts to save:

- a full-page screenshot in `artifacts/`
- a Playwright trace archive (`*-trace.zip`) in `artifacts/`
- both files as attachments in the Allure results

Open a trace locally with:

```bash
uv run playwright show-trace artifacts/<test-name>-trace.zip
```

The exact filename is based on the pytest node ID. The `artifacts/` and `allure-results/` directories are generated output and are intentionally excluded from Git.

The GitHub Actions workflow uploads these directories as the `playwright-test-artifacts` artifact, including when tests fail. Download the artifact from the workflow run's **Artifacts** section.

## Design notes

### Page Object Model

- `BasePage` contains shared page-level behavior, including navigation.
- `LoginPage` represents the login page and exposes user-oriented actions.
- `model/elements` contains lightweight wrappers for common element operations.
- `tests` contains scenarios and assertions, keeping test intent separate from page interaction details.

### Locator strategy

Page Objects prefer accessible Playwright locators such as `get_by_label()` and `get_by_role()`. These locators express how a user or assistive technology identifies an element and are generally less coupled to the page's CSS implementation than long class selectors. A CSS locator is retained for the error message where the page exposes a stable `#error` identifier.

### Assertions

Tests use Playwright's `expect` API. Its assertions automatically retry until the expected state is reached or the configured timeout expires, which is more reliable than immediately reading a value and asserting it once.

## Continuous integration

GitHub Actions runs the suite on pushes, pull requests, and manual dispatches. The workflow installs Python dependencies and Chromium, runs pytest, and uploads Allure results plus failure artifacts even if the test step fails.

## Scope and limitations

- The tests run against a public demo website that is outside this repository's control. Site changes, network problems, or downtime can affect results.
- The credentials in the scenarios are public practice credentials for the demo application, not private account credentials.
- The current suite focuses on the login journey; it is not intended to represent broad production application coverage.
- Screenshots and traces are collected for test-call failures. Failures during fixture setup may not have a usable page to capture.
