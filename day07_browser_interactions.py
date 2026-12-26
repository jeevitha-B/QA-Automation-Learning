from selenium import webdriver
from selenium.webdriver import Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.action_chains import ActionChains
url = "https://the-internet.herokuapp.com/javascript_alerts"
driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get(url)
    wait = WebDriverWait(driver, 10)
    print("Page Title:", driver.title)

    #Accept alert
    wait.until(EC.element_to_be_clickable((By.XPATH,'//button[text()="Click for JS Alert"]'))).click()
    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.accept()
    #Dismiss a alert
    wait.until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Click for JS Confirm"]'))).click()
    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.dismiss()
    #Prompt alert
    wait.until(EC.element_to_be_clickable((By.XPATH, '//button[text()="Click for JS Prompt"]'))).click()
    alert = wait.until(EC.alert_is_present())
    print(alert.text)
    alert.send_keys("accepted")
    alert.accept()

    #Frames
    driver.switch_to.new_window("tab")
    driver.get("https://the-internet.herokuapp.com/iframe")
    wait.until(
        EC.frame_to_be_available_and_switch_to_it(
            (By.ID, "mce_0_ifr")
        )
    )
    content = driver.find_element(By.XPATH,"//body[@id='tinymce']").text
    print(content)
    driver.switch_to.parent_frame()

    #Multiple windows
    driver.switch_to.new_window("tab")
    driver.get("https://the-internet.herokuapp.com/windows")
    parent = driver.current_window_handle
    existing_handles = set(driver.window_handles)

    # Click a link that opens a new window
    element = driver.find_element(By.XPATH,"//a[text()='Click Here']")
    element.click()

    wait.until(
        EC.new_window_is_opened(list(existing_handles))
    )

    new_handle = (
            set(driver.window_handles) - existing_handles
    ).pop()

    driver.switch_to.window(new_handle)

    print(driver.title)

    driver.close()
    driver.switch_to.window(parent)


finally:
    driver.quit()