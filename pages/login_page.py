from selenium.webdriver.common.by import By
from utils.wait_utils import WaitUtils

class LoginPage:

    def __init__(self, driver):
        self.driver = driver
        self.wait = WaitUtils(driver)

    # ✅ Locators (MUST be inside class)
    username = (By.ID, "username")
    password = (By.ID, "password")
    login_btn = (By.CSS_SELECTOR, "button[type='submit']")
    flash_msg = (By.ID, "flash")

    # ✅ Actions
    def enter_username(self, user):
        self.wait.wait_for_element(self.username).send_keys(user)

    def enter_password(self, pwd):
        self.wait.wait_for_element(self.password).send_keys(pwd)

    def click_login(self):
        self.wait.wait_for_element(self.login_btn).click()

    def get_success_message(self):
        return self.wait.wait_for_element(self.flash_msg).text