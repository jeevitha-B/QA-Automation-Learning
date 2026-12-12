from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.saucedemo.com/")
print(driver.title)
driver.find_element(By.XPATH,"//input[@id='user-name']").send_keys("standard_user")
driver.find_element(By.XPATH,"//input[@data-test='password']").send_keys("secret_sauce")
driver.find_element(By.NAME,"login-button").click()
print(driver.current_url)
print(driver.title)
title_element = driver.find_element(By.XPATH,"//div[text()='Swag Labs']")
product_element = driver.find_element(By.CLASS_NAME,"inventory_list")
assert title_element.is_displayed() and product_element.is_displayed()
