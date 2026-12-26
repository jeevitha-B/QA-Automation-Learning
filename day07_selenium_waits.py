import time

url = "https://www.saucedemo.com/"
username = "standard_user"
password = "secret_sauce"

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    print("Page Title:", driver.title)
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@id='user-name']"))).send_keys(username)
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@data-test='password']"))).send_keys(password)
    # driver.find_element(By.XPATH, "//input[@id='user-name']").send_keys(username)
    # driver.find_element(By.XPATH, "//input[@data-test='password']").send_keys(password)
    #driver.find_element(By.NAME, "login-button").click()
    wait.until(EC.element_to_be_clickable((By.NAME, "login-button"))).click()
    title_element = driver.find_element(By.XPATH, "//div[text()='Swag Labs']")
    product_element = driver.find_element(By.CLASS_NAME, "inventory_list")
    result = title_element.is_displayed() and product_element.is_displayed()
    print("Login Test:",result)
    # add products to cart
    products = [
        "Sauce Labs Backpack",
        "Sauce Labs Bike Light"
    ]

    # Add products using dynamic XPath
    for product in products:
        locator = (
            f"//div[@class='inventory_item']"
            f"[.//div[text()='{product}']]"
            "//button[starts-with(@id,'add-to-cart')]"
        )
        driver.find_element(By.XPATH, locator).click()

    # Validate cart count
    # cart_count = driver.find_element(
    #     By.CSS_SELECTOR, ".shopping_cart_badge"
    # ).text
    cart_count = wait.until(EC.text_to_be_present_in_element((By.CSS_SELECTOR, ".shopping_cart_badge"),"2"))

    # assert int(cart_count) == len(products), "Cart count mismatch"

    print("Cart Count:", cart_count)

    # Open cart
    wait.until(EC.element_to_be_clickable((By.CSS_SELECTOR, ".shopping_cart_link"))).click()
    # driver.find_element(
    #     By.CSS_SELECTOR, ".shopping_cart_link"
    # ).click()

    # Retrieve actual product names
    # cart_items = driver.find_elements(
    #     By.CSS_SELECTOR, ".inventory_item_name"
    # )
    cart_items = wait.until(EC.visibility_of_all_elements_located((By.CSS_SELECTOR, ".inventory_item_name")))
    cart_item_names = [item.text for item in cart_items]

    # Validate products
    assert sorted(cart_item_names) == sorted(products), "Product mismatch"

    print("Product Validation: Pass")

finally:
    driver.quit()