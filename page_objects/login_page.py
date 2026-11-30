from playwright.sync_api import Page

from model.elements.button import Button
from model.elements.element import Element
from model.elements.input import Input
from page_objects.base_page import BasePage


class LoginPage(BasePage):
    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        self.username_input = Input(page, page.get_by_label("Username"))
        self.password_input = Input(page, page.get_by_label("Password"))
        self.login_button = Button(page, page.get_by_role("button", name="Submit"))
        self.header_title = Element(page, page.get_by_role("heading", name="Logged In Successfully"))
        self.error_message = Element(page, page.locator("#error"))
        self.logout_button = Button(page, page.get_by_role("link", name="Log out"))

    def wait_for_page_content(self) -> None:
        self.login_button.wait_for_clickability(timeout=5000)

    def fill_username_field(self, value: str) -> None:
        self.username_input.fill(value)

    def fill_password_field(self, value: str) -> None:
        self.password_input.fill(value)

    def click_login_button(self) -> None:
        self.login_button.click()
