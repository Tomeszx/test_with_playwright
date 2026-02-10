import re
import pytest
from playwright.sync_api import expect, Page
from page_objects.login_page import LoginPage


def test_login_to_service_with_correct_credentials(login_page: LoginPage, clean_page: Page):
    login_page.open("https://practicetestautomation.com/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field('student')
    login_page.fill_password_field('Password123')
    login_page.click_login_button()
    expect(clean_page).to_have_url(re.compile(r".*/logged-in-successfully/$"))
    expect(login_page.logout_button.locator).to_be_enabled()
    expect(login_page.header_title.locator).to_have_text('Logged In Successfully')


def test_login_to_service_with_incorrect_login_password(login_page: LoginPage):
    login_page.open("https://practicetestautomation.com/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field("student")
    login_page.click_login_button()
    expect(login_page.error_message.locator).to_have_text('Your password is invalid!')


def test_login_to_service_with_incorrect_login(login_page: LoginPage):
    login_page.open("https://practicetestautomation.com/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field("not_existing_student")
    login_page.click_login_button()
    expect(login_page.error_message.locator).to_have_text('Your username is invalid!')


def test_login_to_service_with_only_password(login_page: LoginPage):
    login_page.open("https://practicetestautomation.com/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_password_field('some_password')
    login_page.click_login_button()
    expect(login_page.error_message.locator).to_have_text('Your username is invalid!')


@pytest.mark.parametrize(
    "username, password", [
        ("admin", "admin"),
        ("123", "123"),
        ("\\", "\\"),
        ("&.\\", "...")
    ]
)
def test_login_to_service_with_invalid_credentials(login_page: LoginPage, username, password):
    login_page.open("https://practicetestautomation.com/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field(username)
    login_page.fill_password_field(password)
    login_page.click_login_button()
    expect(login_page.login_button.locator).to_be_visible()
    expect(login_page.error_message.locator).to_have_text('Your username is invalid!')
