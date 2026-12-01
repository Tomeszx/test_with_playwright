from __future__ import annotations

import re

import allure
from playwright.sync_api import Page, expect

from model.elements import Button, Element
from page_objects.base_page import BasePage


class LoggedInPage(BasePage):
    PATH = "/logged-in-successfully/"

    def __init__(self, page: Page, base_url: str = "") -> None:
        super().__init__(page, base_url)
        header_locator = page.get_by_role("heading", name="Logged In Successfully")
        self.header_title = Element(page, header_locator)
        self.content_text = Element(page, page.locator(".post-content"))
        self.logout_button = Button(page, page.get_by_role("link", name="Log out"))

    @allure.step("Verify user is logged in successfully")
    def should_be_logged_in(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*/logged-in-successfully/$"))
        expect(self.header_title.locator).to_have_text("Logged In Successfully")
        expect(self.logout_button.locator).to_be_visible()

    @allure.step("Click Log out")
    def logout(self) -> None:
        self.logout_button.click()
