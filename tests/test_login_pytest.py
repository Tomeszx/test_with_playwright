import os

import allure
import pytest

from page_objects.logged_in_page import LoggedInPage
from page_objects.login_page import LoginPage

VALID_USER = os.getenv("TEST_USER", "student")
VALID_PASSWORD = os.getenv("TEST_PASSWORD", "Password123")


@allure.epic("Authentication")
@allure.feature("Login & Logout")
class TestAuthentication:
    @pytest.mark.smoke
    @pytest.mark.regression
    @allure.story("Successful login and logout")
    @allure.severity(allure.severity_level.CRITICAL)
    def test_successful_login_and_logout(
        self, login_page: LoginPage, logged_in_page: LoggedInPage
    ) -> None:
        login_page.open_login_page()
        login_page.login_as(VALID_USER, VALID_PASSWORD)

        logged_in_page.should_be_logged_in()

        logged_in_page.logout()
        login_page.should_stay_on_login_page()

    @pytest.mark.regression
    @allure.story("Invalid password")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_invalid_password(self, login_page: LoginPage) -> None:
        login_page.open_login_page()
        login_page.login_as(VALID_USER, "WrongPassword123!")

        login_page.should_stay_on_login_page()
        login_page.should_show_error("Your password is invalid!")

    @pytest.mark.regression
    @allure.story("Missing password")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_empty_password(self, login_page: LoginPage) -> None:
        login_page.open_login_page()
        login_page.fill_username(VALID_USER)
        login_page.submit()

        login_page.should_stay_on_login_page()
        login_page.should_show_error("Your password is invalid!")

    @pytest.mark.regression
    @allure.story("Unknown username")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_unknown_username(self, login_page: LoginPage) -> None:
        login_page.open_login_page()
        login_page.login_as("non_existent_student", VALID_PASSWORD)

        login_page.should_stay_on_login_page()
        login_page.should_show_error("Your username is invalid!")

    @pytest.mark.regression
    @allure.story("Missing username")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_empty_username(self, login_page: LoginPage) -> None:
        login_page.open_login_page()
        login_page.fill_password(VALID_PASSWORD)
        login_page.submit()

        login_page.should_stay_on_login_page()
        login_page.should_show_error("Your username is invalid!")

    @pytest.mark.parametrize(
        ("username", "password"),
        [
            pytest.param("admin", "admin", id="default-admin-credentials"),
            pytest.param("123", "123", id="numeric-credentials"),
            pytest.param("\\", "\\", id="backslash-characters"),
            pytest.param("&.\\", "...", id="special-characters"),
        ],
    )
    @pytest.mark.regression
    @allure.story("Invalid credential combinations")
    @allure.severity(allure.severity_level.NORMAL)
    def test_login_with_invalid_credential_combinations(
        self, login_page: LoginPage, username: str, password: str
    ) -> None:
        login_page.open_login_page()
        login_page.login_as(username, password)

        login_page.should_stay_on_login_page()
        login_page.should_show_error("Your username is invalid!")
