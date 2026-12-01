from __future__ import annotations

from urllib.parse import urljoin

import allure
from playwright.sync_api import Page


class BasePage:
    PATH: str = "/"

    def __init__(self, page: Page, base_url: str = "") -> None:
        self.page = page
        self.base_url = base_url

    @allure.step("Open URL path: {path}")
    def open(self, path: str | None = None) -> None:
        target_path = path if path is not None else self.PATH
        if self.base_url and target_path.startswith("/"):
            target = urljoin(self.base_url.rstrip("/") + "/", target_path.lstrip("/"))
        else:
            target = target_path
        self.page.goto(target)
