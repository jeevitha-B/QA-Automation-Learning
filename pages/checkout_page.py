from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class CheckoutPage(BasePage):

    FIRST_NAME = (By.ID, "first-name")
    LAST_NAME = (By.ID, "last-name")
    POSTAL_CODE = (By.ID, "postal-code")
    CONTINUE_BUTTON = (By.ID, "continue")
    FINISH_BUTTON = (By.ID, "finish")
    SUCCESS_MESSAGE = (By.CLASS_NAME, "complete-header")
    PRODUCT_NAMES = (By.CLASS_NAME, "inventory_item_name")
    TOTAL_AMOUNT = (By.CLASS_NAME, "summary_total_label")

    def enter_customer_details(self, first_name, last_name, postal_code):
        self.send_keys(self.FIRST_NAME, first_name)
        self.send_keys(self.LAST_NAME, last_name)
        self.send_keys(self.POSTAL_CODE, postal_code)

    def continue_checkout(self):
        self.click(self.CONTINUE_BUTTON)

    def get_checkout_products(self):
        elements = self.find_elements(self.PRODUCT_NAMES)
        return [element.text for element in elements]

    def get_total_amount(self):
        return self.get_text(self.TOTAL_AMOUNT)

    def finish_checkout(self):
        self.click(self.FINISH_BUTTON)

    def get_success_message(self):
        return self.get_text(self.SUCCESS_MESSAGE)