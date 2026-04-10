from selenium.webdriver.common.by import By

class GooglePage:

    def __init__(self, driver):
        self.driver = driver

    search_box = (By.NAME, "q")

    def enter_search(self, text):
        self.driver.find_element(*self.search_box).send_keys(text)