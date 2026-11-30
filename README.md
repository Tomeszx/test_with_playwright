# Playwright UI Tests

A small UI test automation project built with **Python**, **Playwright**, **pytest**, and **pytest-playwright**.

The current test suite covers the login flow on the public practice application [Practice Test Automation](https://practicetestautomation.com/practice-test-login/).

## What is covered

- Successful login with valid credentials
- Login attempt with an incorrect password
- Login attempt with an unknown username
- Login attempt with only a password
- Parameterized checks for invalid credential combinations

## Tech stack

- Python 3.13+
- Playwright (synchronous API)
- pytest
- pytest-playwright
- uv for dependency and environment management

## Project structure

```text
.
├── model/
│   └── elements/          # Reusable UI element wrappers
├── page_objects/          # Page Object Model classes
├── tests/
│   ├── conftest.py        # Shared pytest fixtures
│   └── test_login_pytest.py
├── pytest.ini
├── pyproject.toml
└── uv.lock
```

## Prerequisites

- Python 3.13 or newer
- [uv](https://docs.astral.sh/uv/)
- Git

Install uv if it is not already installed:

```bash
pip install uv
```

## Setup

Clone the repository and move into the project directory:

```bash
git clone https://github.com/Tomeszx/test_with_playwright.git
cd test_with_playwright
```

Install the project dependencies:

```bash
uv sync
```

Install the Chromium browser used by Playwright:

```bash
uv run playwright install chromium
```

On Linux CI machines or a fresh Linux environment, install browser system dependencies as well:

```bash
uv run playwright install --with-deps chromium
```

## Running the tests

Run the complete test suite:

```bash
uv run pytest
```

Run tests with more detailed output:

```bash
uv run pytest -v
```

Run a single test module:

```bash
uv run pytest tests/test_login_pytest.py
```

Run one test by its name:

```bash
uv run pytest -k successful_login
```

## Configuration

The target application URL is configured through the `BASE_URL` environment variable. If it is not set, tests use:

```text
https://practicetestautomation.com
```

Example:

```bash
BASE_URL=https://practicetestautomation.com uv run pytest
```

The browser runs in headless mode by default through the shared pytest fixture configuration.

## Design

The project uses the Page Object Model (POM):

- `BasePage` contains shared page-level behavior.
- `LoginPage` exposes the login page's elements and user actions.
- `model/elements` contains lightweight wrappers around Playwright locators.
- `tests` contains test scenarios and assertions.

Assertions are made with Playwright's `expect` API, which provides retrying assertions for UI state.

## Notes

- These are end-to-end UI tests against a public practice website, so they require an internet connection.
- The target website is outside this repository's control. A site update or temporary outage may affect test results.
- The credentials used by the scenarios are publicly documented practice credentials, not private account credentials.
- The project currently demonstrates a focused login test suite; it is not intended to represent broad production application coverage.

## Possible next improvements

- Add CI execution for pull requests and pushes.
- Capture screenshots and traces when a test fails.
- Add a test report (for example, pytest-html or Allure).
- Expand coverage to additional user journeys.
- Prefer accessible selectors such as `get_by_role` and `get_by_label` where the application supports them.
