from pages.login_page import LoginPage


def test_valid_login(driver, base_url):
    login_page = LoginPage(driver)
    login_page.open_url(base_url)
    login_page.login("standard_user", "secret_sauce")

    assert "inventory.html" in driver.current_url




# import time
#
# url = "https://www.saucedemo.com/"
# username = "standard_user"
# password = "secret_sauce"
#
# from selenium import webdriver
# from selenium.webdriver.common.by import By
#
# driver = webdriver.Chrome()
#
# try:
#     driver.maximize_window()
#     driver.get(url)
#
#     print("Page Title:", driver.title)
#     driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys(username)
#     driver.find_element(By.XPATH, "//input[@data-test='password']").send_keys(password)
#     driver.find_element(By.NAME, "login-button").click()
#     title_element = driver.find_element(By.XPATH, "//div[text()='Swag Labs']")
#     product_element = driver.find_element(By.CLASS_NAME, "inventory_list")
#     result = title_element.is_displayed() and product_element.is_displayed()
#     print("Login Test:",result)
#     # add products to cart
#     products = [
#         "Sauce Labs Backpack",
#         "Sauce Labs Bike Light"
#     ]
#
#     # Add products using dynamic XPath
#     for product in products:
#         locator = (
#             f"//div[@class='inventory_item']"
#             f"[.//div[text()='{product}']]"
#             "//button[starts-with(@id,'add-to-cart')]"
#         )
#         driver.find_element(By.XPATH, locator).click()
#
#     # Validate cart count
#     cart_count = driver.find_element(
#         By.CSS_SELECTOR, ".shopping_cart_badge"
#     ).text
#
#     assert int(cart_count) == len(products), "Cart count mismatch"
#
#     print("Cart Count:", cart_count)
#
#     # Open cart
#     driver.find_element(
#         By.CSS_SELECTOR, ".shopping_cart_link"
#     ).click()
#
#     # Retrieve actual product names
#     cart_items = driver.find_elements(
#         By.CSS_SELECTOR, ".inventory_item_name"
#     )
#
#     cart_item_names = [item.text for item in cart_items]
#
#     # Validate products
#     assert sorted(cart_item_names) == sorted(products), "Product mismatch"
#
#     print("Product Validation: Pass")
#
# finally:
#     driver.quit()