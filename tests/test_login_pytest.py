import re

import allure
import pytest
from playwright.sync_api import Page, expect

from page_objects.login_page import LoginPage


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.smoke
@pytest.mark.regression
@allure.story("Successful login")
@allure.severity(allure.severity_level.CRITICAL)
def test_login_to_service_with_correct_credentials(login_page: LoginPage, page: Page):
    login_page.open("/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field("student")
    login_page.fill_password_field("Password123")
    login_page.click_login_button()

    expect(page).to_have_url(re.compile(r".*/logged-in-successfully/$"))
    expect(login_page.logout_button.locator).to_be_enabled()
    expect(login_page.header_title.locator).to_have_text("Logged In Successfully")


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.regression
@allure.story("Invalid password")
@allure.severity(allure.severity_level.NORMAL)
def test_login_to_service_with_incorrect_login_password(login_page: LoginPage):
    login_page.open("/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field("student")
    login_page.click_login_button()

    expect(login_page.error_message.locator).to_have_text("Your password is invalid!")


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.regression
@allure.story("Unknown username")
@allure.severity(allure.severity_level.NORMAL)
def test_login_to_service_with_incorrect_login(login_page: LoginPage):
    login_page.open("/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field("not_existing_student")
    login_page.click_login_button()

    expect(login_page.error_message.locator).to_have_text("Your username is invalid!")


@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.regression
@allure.story("Missing username")
@allure.severity(allure.severity_level.NORMAL)
def test_login_to_service_with_only_password(login_page: LoginPage):
    login_page.open("/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_password_field("some_password")
    login_page.click_login_button()

    expect(login_page.error_message.locator).to_have_text("Your username is invalid!")


@pytest.mark.parametrize(
    "username,password",
    [
        pytest.param("admin", "admin", id="admin-credentials"),
        pytest.param("123", "123", id="numeric-credentials"),
        pytest.param("\\", "\\", id="backslash-credentials"),
        pytest.param("&.\\", "...", id="special-characters"),
    ],
)
@allure.epic("Authentication")
@allure.feature("Login")
@pytest.mark.regression
@allure.story("Invalid credential combinations")
@allure.severity(allure.severity_level.NORMAL)
def test_login_to_service_with_invalid_credentials(
    login_page: LoginPage, username: str, password: str
):
    login_page.open("/practice-test-login/")
    login_page.wait_for_page_content()
    login_page.fill_username_field(username)
    login_page.fill_password_field(password)
    login_page.click_login_button()

    expect(login_page.login_button.locator).to_be_visible()
    expect(login_page.error_message.locator).to_have_text("Your username is invalid!")
