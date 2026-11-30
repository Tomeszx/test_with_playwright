import os

import pytest
from playwright.sync_api import Page

from page_objects.login_page import LoginPage


@pytest.fixture(scope="session")
def base_url() -> str:
    return os.getenv("BASE_URL", "https://practicetestautomation.com")


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args):
    return {
        **browser_type_launch_args,
        "headless": True,
    }


@pytest.fixture
def login_page(page: Page, base_url: str) -> LoginPage:
    return LoginPage(page, base_url=base_url)
