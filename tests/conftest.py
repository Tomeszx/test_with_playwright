import pytest
import collections
from playwright.sync_api import sync_playwright, Playwright, Browser, BrowserContext, Page
from page_objects.login_page import LoginPage


@pytest.fixture(scope="session")
def playwright():
    with sync_playwright() as p:
        yield p


@pytest.fixture(scope="session")
def browser(playwright: Playwright):
    browser = playwright.chromium.launch(headless=False)
    yield browser
    browser.close()


@pytest.fixture(scope="session")
def context(browser: Browser):
    context = browser.new_context()
    yield context
    context.close()


@pytest.fixture(scope="session")
def page(browser: Browser):
    yield browser.new_page()
    browser.close()


@pytest.fixture
def clean_page(context, page) -> Page:
    client = context.new_cdp_session(page)
    client.send("Storage.clearDataForOrigin", {
        "origin": "*",
        "storageTypes": "all"
    })
    return page


@pytest.fixture
def login_page(clean_page: Page) -> LoginPage:
    return LoginPage(clean_page)
