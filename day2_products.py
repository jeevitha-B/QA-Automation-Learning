from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
#print(driver.title)
driver.find_element(By.XPATH,"//input[@id='user-name']").send_keys("standard_user")
driver.find_element(By.CSS_SELECTOR,"#user-name")
driver.find_element(
    By.CSS_SELECTOR,
    "input[data-test='password']"
)
driver.find_element(By.XPATH,"//input[@data-test='password']").send_keys("secret_sauce")
driver.find_element(By.XPATH,"//input[contains(@name,'login')]").click()
driver.find_element(By.XPATH,"//input[starts-with(@name,'login']").click()
#print(driver.current_url)
#print(driver.title)
title_element = driver.find_element(By.XPATH,"//div[text()='Swag Labs']")
products_elem = driver.find_element(By.XPATH,"//span[text()='Products']")
product_element = driver.find_element(By.CLASS_NAME,"inventory_list")
assert title_element.is_displayed() and product_element.is_displayed()

backpack_element = driver.find_element(By.XPATH,"//div[text()='Sauce Labs Backpack']")
backpack_element.click()
back_to_product_button = driver.find_element(By.XPATH,"//button[@name='back-to-products']")
product_detail = driver.find_element(By.XPATH,"//div[@class='inventory_details_name large_size']")
assert back_to_product_button.is_displayed() and product_detail.is_displayed()

# products_list = driver.find_elements(By.CLASS_NAME,"inventory_item_name")
# print(len(list(products_list)))
# for product in products_list:
#     print(product.text)
