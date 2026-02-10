from __future__ import annotations
from playwright.sync_api import Page


class BasePage:
    def __init__(self, page: Page):
        self.page = page

    def open(self, website: str) -> None:
        self.page.goto(website)
