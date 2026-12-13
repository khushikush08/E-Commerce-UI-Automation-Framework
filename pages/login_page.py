from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    URL = "https://www.saucedemo.com/"
    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN = (By.ID, "login-button")
    ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def open(self):
        self.driver.get(self.URL)
        self.find(self.USERNAME)
        return self

    def login(self, username, password):
        self.find(self.USERNAME).clear()
        self.find(self.USERNAME).send_keys(username)
        self.find(self.PASSWORD).clear()
        self.find(self.PASSWORD).send_keys(password)
        self.click(self.LOGIN)

    def error_message(self):
        return self.text(self.ERROR)
