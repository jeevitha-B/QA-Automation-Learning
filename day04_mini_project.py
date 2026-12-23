from abc import ABC, abstractclassmethod
from selenium import webdriver
class Basepage(ABC):

    def __init__(self):
        self.driver = webdriver.Chrome()

    def click_element(self,element):
        element.click()
    def enter_text(self,element,text):
        element.send_keys(text)

    @abstractclassmethod
    def open_page(self,url):
        self.driver.get(url)


class LoginPage(Basepage):

    def __init__(self,username,password):
        super.__init__()
    def open_page(self,url):
        print("open login page")

    def login(self,url,username,password):
        self.open_page(url)
        usrname_element = self.driver.find_element_by_name("username")
        self.enter_text(username)
        password_element = self.driver.find_element_by_name("password")

class ProductPage(Basepage):
    def __init__(self,username,password):
        super.__init__()

    def open_page(self,url):
        self.driver.get(url)
        print("open product page")

    def select_product(self,product):
        self.driver.select_by_visible_text(product)
from abc import ABC, abstractmethod
from selenium import webdriver
from selenium.webdriver.common.by import By


class BasePage(ABC):

    def __init__(self, driver):
        self.driver = driver

    def click_element(self, locator):
        self.driver.find_element(*locator).click()

    def enter_text(self, locator, text):
        self.driver.find_element(*locator).send_keys(text)

    @abstractmethod
    def open_page(self):
        pass


class LoginPage(BasePage):

    USERNAME = (By.ID, "user-name")
    PASSWORD = (By.ID, "password")
    LOGIN_BUTTON = (By.ID, "login-button")

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.driver.get("https://www.saucedemo.com/")

    def login(self, username, password):
        self.enter_text(self.USERNAME, username)
        self.enter_text(self.PASSWORD, password)
        self.click_element(self.LOGIN_BUTTON)


class ProductPage(BasePage):

    def __init__(self, driver):
        super().__init__(driver)

    def open_page(self):
        self.driver.get(
            "https://www.saucedemo.com/inventory.html"
        )

    def select_product(self, product):
        self.click_element((By.LINK_TEXT, product))


# Test execution

driver = webdriver.Chrome()

try:
    login_page = LoginPage(driver)
    login_page.open_page()
    login_page.login("standard_user", "secret_sauce")

    product_page = ProductPage(driver)
    product_page.open_page()
    product_page.select_product("Sauce Labs Backpack")

finally:
    driver.quit()

