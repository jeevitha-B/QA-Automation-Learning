from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class BasePage:

    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def open_url(self, url):
        self.driver.get(url)

    def get_title(self):
        return self.driver.title

    def get_current_url(self):
        return self.driver.current_url

    def find_element(self, locator):
        return self.wait.until(
            EC.visibility_of_element_located(locator)
        )

    def find_elements(self, locator):
        return self.wait.until(
            EC.visibility_of_all_elements_located(locator)
        )

    def get_text(self, locator):
        return self.find_element(locator).text

    def send_keys(self, locator, keys):
        element = self.find_element(locator)
        element.clear()
        element.send_keys(keys)

    def click(self, locator):
        self.wait.until(
            EC.element_to_be_clickable(locator)
        ).click()

    def is_displayed(self, locator):
        return self.find_element(locator).is_displayed()

    def select_dropdown(self, locator, selector, selector_value):
        select = Select(self.find_element(locator))

        if selector == "visible_text":
            select.select_by_visible_text(selector_value)

        elif selector == "value":
            select.select_by_value(selector_value)

        elif selector == "index":
            select.select_by_index(selector_value)

        else:
            raise ValueError("Invalid dropdown selection method")

    def wait_for_url(self, expected_url):
        return self.wait.until(
            EC.url_contains(expected_url)
        )

    def take_screenshot(self, filename):
        return self.driver.save_screenshot(filename)