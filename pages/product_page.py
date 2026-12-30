from pages.base_page import BasePage
from selenium.webdriver.common.by import By


class ProductPage(BasePage):

    PRODUCT_NAMES = (By.CSS_SELECTOR, ".inventory_item_name")

    ADD_PRODUCT = (
        "//div[@class='inventory_item']"
        "[.//div[text()='{0}']]"
        "//button[starts-with(@id,'add-to-cart')]"
    )

    CART_COUNT = (By.CSS_SELECTOR, ".shopping_cart_badge")
    CART_ICON = (By.CSS_SELECTOR, ".shopping_cart_link")
    SORT_DROPDOWN = (By.CLASS_NAME, "product_sort_container")

    def get_product_names(self):
        elements = self.find_elements(self.PRODUCT_NAMES)
        return [element.text for element in elements]

    def add_product_to_cart(self, product_name):
        locator = self.ADD_PRODUCT.format(product_name)
        self.click((By.XPATH, locator))

    def get_cart_count(self):
        return int(self.get_text(self.CART_COUNT))

    def open_cart(self):
        self.click(self.CART_ICON)

    def sort_products(self, sort_value):
        self.select_dropdown(
            locator=self.SORT_DROPDOWN,
            selector="value",
            selector_value=sort_value
        )