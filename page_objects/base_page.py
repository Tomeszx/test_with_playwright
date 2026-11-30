from __future__ import annotations
from playwright.sync_api import Page
from urllib.parse import urljoin


class BasePage:
    def __init__(self, page: Page, base_url: str = ""):
        self.page = page
        self.base_url = base_url

    def open(self, url: str):
        if self.base_url and url.startswith("/"):
            target = urljoin(self.base_url.rstrip("/") + "/", url.lstrip("/"))
        else:
            target = url
        self.page.goto(target)
