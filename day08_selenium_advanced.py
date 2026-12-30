url = "https://www.saucedemo.com/"
username = "standard_user"
password = "secret_sauce"

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.chrome.options import Options

options = Options()

options.add_argument("--headless")

driver = webdriver.Chrome(options=options)

try:
    driver.maximize_window()
    driver.get(url)
    wait = WebDriverWait(driver, 10)

    print("Page Title:", driver.title)
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@id='user-name']"))).send_keys(username)
    wait.until(EC.visibility_of_element_located((By.XPATH, "//input[@data-test='password']"))).send_keys(password)
    wait.until(EC.element_to_be_clickable((By.NAME, "login-button"))).click()
    title_element = driver.find_element(By.XPATH, "//div[text()='Swag Labs']")
    product_element = driver.find_element(By.CLASS_NAME, "inventory_list")
    result = title_element.is_displayed() and product_element.is_displayed()
    print("Login Test:",result)

    locator = (
            f"//div[@class='inventory_item']"
            f"[.//div[text()='Sauce Labs Backpack']]"
        )
    element = driver.find_element(By.XPATH,locator)
    result = element.text
    driver.refresh()
    try:
        result = element.text
    except:
        driver.save_screenshot("screenshot.png")
        raise
    element = driver.find_element(By.XPATH, locator)
    result = element.text
    print("Product Test:",result)




finally:
    driver.quit()