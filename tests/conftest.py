from __future__ import annotations

import os
import warnings
from pathlib import Path

import allure
import pytest
from playwright.sync_api import Page

from page_objects.logged_in_page import LoggedInPage
from page_objects.login_page import LoginPage

ARTIFACTS_DIR = Path("artifacts")


def build_artifact_stem(nodeid: str) -> str:
    """Convert a pytest node ID into a filesystem-safe artifact filename stem."""
    return "".join(char if char.isalnum() or char in "-_." else "_" for char in nodeid)


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://practicetestautomation.com")


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args: dict) -> dict:
    headless_env = os.getenv("HEADLESS")
    if headless_env is not None:
        headless = headless_env.strip().lower() not in {"0", "false", "no"}
        return {**browser_type_launch_args, "headless": headless}
    return browser_type_launch_args


@pytest.fixture
def login_page(page: Page, base_url: str) -> LoginPage:
    return LoginPage(page, base_url=base_url)


@pytest.fixture
def logged_in_page(page: Page, base_url: str) -> LoggedInPage:
    return LoggedInPage(page, base_url=base_url)


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item: pytest.Item, call: pytest.CallInfo):
    outcome = yield
    report = outcome.get_result()
    setattr(item, f"rep_{report.when}", report)


@pytest.fixture(autouse=True)
def collect_failure_artifacts(request: pytest.FixtureRequest, page: Page):
    ARTIFACTS_DIR.mkdir(exist_ok=True)
    page.context.tracing.start(screenshots=True, snapshots=True, sources=True)

    yield

    rep_setup = getattr(request.node, "rep_setup", None)
    rep_call = getattr(request.node, "rep_call", None)
    failed = (rep_setup is not None and rep_setup.failed) or (
        rep_call is not None and rep_call.failed
    )

    safe_name = build_artifact_stem(request.node.nodeid)

    if failed:
        screenshot_path = ARTIFACTS_DIR / f"{safe_name}.png"
        trace_path = ARTIFACTS_DIR / f"{safe_name}-trace.zip"

        try:
            page.screenshot(path=str(screenshot_path), full_page=True)
            allure.attach.file(
                str(screenshot_path),
                name="Failure screenshot",
                attachment_type=allure.attachment_type.PNG,
            )
        except Exception as error:  # noqa: BLE001
            warnings.warn(
                f"Could not capture screenshot: {error}", pytest.PytestWarning, stacklevel=2
            )

        try:
            page.context.tracing.stop(path=str(trace_path))
            allure.attach.file(
                str(trace_path),
                name="Playwright trace",
                attachment_type=allure.attachment_type.ZIP,
            )
        except Exception as error:  # noqa: BLE001
            warnings.warn(
                f"Could not save Playwright trace: {error}", pytest.PytestWarning, stacklevel=2
            )
    else:
        page.context.tracing.stop()
