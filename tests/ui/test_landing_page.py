from pages.landing_main_page import LandingMainPage
from playwright.sync_api import expect
import pytest


@pytest.mark.smoke
@pytest.mark.regression
def test_successful_login(page):
    landing_main_page = LandingMainPage(page)

    landing_main_page.navigate()
    landing_main_page.open_auth_modal()
    landing_main_page.login_with_email_code("tehnyaka@gmail.com", "12345")

    expect(page).to_have_url("https://test.pstv.ru/profile")


@pytest.mark.negative
def test_invalid_auth_code(page):
    pass
