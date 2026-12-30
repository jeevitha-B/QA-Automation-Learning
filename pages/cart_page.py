from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class CartPage(BasePage):
    cart_items = (By.CSS_SELECTOR, ".inventory_item_name")
    REMOVE_PRODUCT_ID = "remove-{}"
    CONTINUE_SHOPPING = (By.ID, "continue-shopping")
    CHECKOUT_BUTTON = (By.ID, "checkout")

    def get_cart_products(self):
        elements = self.find_elements(self.cart_items)
        return [element.text for element in elements]

    def remove_product(self, product_name):
        product_id = product_name.lower().replace(" ", "-")
        locator = (By.ID, self.REMOVE_PRODUCT_ID.format(product_id))
        self.click(locator)

    def continue_shopping(self):
        self.click(self.CONTINUE_SHOPPING)

    def proceed_to_checkout(self):
        self.click(self.CHECKOUT_BUTTON)