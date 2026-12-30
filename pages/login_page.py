from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class LoginPage(BasePage):

    username_locator = (By.ID, "user-name")
    password_locator = (By.ID, "password")
    login_btn = (By.ID, "login-button")

    def login(self, username, password):
        self.send_keys(self.username_locator, username)
        self.send_keys(self.password_locator, password)
        self.click(self.login_btn)