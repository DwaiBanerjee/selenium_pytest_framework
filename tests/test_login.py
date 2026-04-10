from pages.login_page import LoginPage
from config.config import BASE_URL, USERNAME, PASSWORD


def test_valid_login(setup):
    driver = setup
    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    login_page.enter_username(USERNAME)
    login_page.enter_password(PASSWORD)
    login_page.click_login()

    success_msg = login_page.get_success_message()

    assert "You logged into a secure area!" in success_msg


def test_invalid_login(setup):
    driver = setup
    driver.get(BASE_URL)

    login_page = LoginPage(driver)

    login_page.enter_username("wrong_user")
    login_page.enter_password("wrong_pass")
    login_page.click_login()

    error_msg = login_page.get_success_message()

    assert "Your username is invalid!" in error_msg