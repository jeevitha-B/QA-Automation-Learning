from time import time

from selenium import webdriver
from selenium.webdriver import ActionChains
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

driver.get("https://www.google.com")

print(driver.title)
element = driver.find_element(By.ID,'ti6dpd')
element.send_keys("Python Selenium")
element.send_keys(Keys.ENTER)
print(driver.current_url)
print(driver.title)

print(driver.title=='Python Selenium - Google Search')
driver.quit()