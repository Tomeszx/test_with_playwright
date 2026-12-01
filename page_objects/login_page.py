from __future__ import annotations

import allure
from playwright.sync_api import Page, expect

from model.elements import Button, Element, Input
from page_objects.base_page import BasePage


class LoginPage(BasePage):
    PATH = "/practice-test-login/"

    def __init__(self, page: Page, base_url: str = "") -> None:
        super().__init__(page, base_url)
        self.username_input = Input(page, page.get_by_label("Username"))
        self.password_input = Input(page, page.get_by_label("Password"))
        self.login_button = Button(page, page.get_by_role("button", name="Submit"))
        self.error_message = Element(page, page.locator("#error"))

    @allure.step("Open Login Page")
    def open_login_page(self) -> LoginPage:
        self.open(self.PATH)
        return self

    @allure.step("Fill username: {username}")
    def fill_username(self, username: str) -> LoginPage:
        self.username_input.fill(username)
        return self

    @allure.step("Fill password")
    def fill_password(self, password: str) -> LoginPage:
        # Intentionally omitting '{password}' from step title to prevent leaking secrets in reports
        self.password_input.fill(password)
        return self

    @allure.step("Click Submit button")
    def submit(self) -> None:
        self.login_button.click()

    @allure.step("Log in as '{username}'")
    def login_as(self, username: str, password: str) -> None:
        self.fill_username(username)
        self.fill_password(password)
        self.submit()

    @allure.step("Verify error message is '{expected_text}'")
    def should_show_error(self, expected_text: str) -> None:
        expect(self.error_message.locator).to_be_visible()
        expect(self.error_message.locator).to_have_text(expected_text)

    @allure.step("Verify login form is still displayed")
    def should_stay_on_login_page(self) -> None:
        expect(self.login_button.locator).to_be_visible()
