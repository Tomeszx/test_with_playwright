from playwright.sync_api import Page
from model.elements.button import Button
from model.elements.element import Element
from model.elements.input import Input
from page_objects.base_page import BasePage


class LoginPage(BasePage):

    def __init__(self, page: Page, base_url: str = ""):
        super().__init__(page, base_url)
        self.username_input = Input(page, '#username')
        self.password_input = Input(page, '#password')
        self.login_button = Button(page, '#submit')
        self.header_title = Element(page, 'h1[class="post-title"]')
        self.error_message = Element(page, '#error')
        self.logout_button = Button(page, '.wp-block-button__link.has-text-color.has-background.has-very-dark-gray-background-color')

    def wait_for_page_content(self):
        self.login_button.wait_for_clickability(timeout=3000)

    def fill_username_field(self, value: str) -> None:
        self.username_input.value = value

    def fill_password_field(self, value: str) -> None:
        self.password_input.value = value

    def click_login_button(self) -> None:
        self.login_button.click()
