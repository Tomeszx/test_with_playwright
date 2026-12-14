from __future__ import annotations

import re

import allure
from playwright.sync_api import Locator, Page, expect

from page_objects.base_page import BasePage


class LoggedInPage(BasePage):
    PATH = "/logged-in-successfully/"

    def __init__(self, page: Page, base_url: str = "") -> None:
        super().__init__(page, base_url)
        self.header_title: Locator = page.get_by_role(
            "heading", name="Logged In Successfully"
        )
        self.content_text: Locator = page.locator(".post-content")
        self.logout_button: Locator = page.get_by_role("link", name="Log out")

    @allure.step("Verify user is logged in successfully")
    def should_be_logged_in(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*/logged-in-successfully/$"))
        expect(self.header_title).to_have_text("Logged In Successfully")
        expect(self.logout_button).to_be_visible()

    @allure.step("Click Log out")
    def logout(self) -> None:
        self.logout_button.click()
