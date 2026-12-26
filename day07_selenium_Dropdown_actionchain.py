

url = "https://www.saucedemo.com/"
username = "standard_user"
password = "secret_sauce"

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains



driver = webdriver.Chrome()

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

    #Fetch all the sorting dropdown options
    from selenium.webdriver.support.ui import Select

    dropdown = driver.find_element(
        By.CLASS_NAME, "product_sort_container"
    )



    select = Select(dropdown)
    print(select.options)
    #Select "Price (low to high)".
    dropdown.click()
    select.select_by_value("lohi")
    #Retrieve all product prices and Remove the dollar symbol and convert prices into floats.
    price_element = driver.find_elements(By.CLASS_NAME,"inventory_item_price")
    price_list = [float(item.text.strip("$")) for item in price_element]
    print(price_list)
    #Assert that prices are sorted in ascending order.
    assert price_list == sorted(price_list)
    #Select "Price (high to low)".
    driver.refresh()
    dropdown_button = wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "product_sort_container")))
    dropdown_button.click()
    select = Select(dropdown_button)
    select.select_by_value("hilo")
    # Retrieve all product prices and Remove the dollar symbol and convert prices into floats.
    price_element = driver.find_elements(By.CLASS_NAME, "inventory_item_price")
    price_list = [float(item.text.strip("$")) for item in price_element]
    print(price_list)
    # Assert that prices are sorted in descending order.
    assert price_list == sorted(price_list, reverse=True)

    #Action chains
    actions = ActionChains(driver)
    first_product_element = driver.find_element(By.CLASS_NAME,"inventory_item_name ")
    actions.move_to_element(first_product_element).perform()
    actions.click(first_product_element).perform()

    back_to_product_button = driver.find_element(By.NAME,"back-to-products")
    assert back_to_product_button.is_displayed()







finally:
    driver.quit()