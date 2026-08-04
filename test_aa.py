import time
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By

def verify(element, name):
    assert element.is_enabled(), f"{name} is not enabled"
    assert element.is_displayed(), f"{name} is not displayed"

def test_login_page_automation():
    chrome_options = Options()
    chrome_options.add_argument("--headless")
    driver = webdriver.Chrome(options=chrome_options)
    driver.maximize_window()
    driver.get("https://practicetestautomation.com/practice-test-login/")

    username = driver.find_element(By.ID, "username")
    password = driver.find_element(By.ID, "password")
    login = driver.find_element(By.ID, "submit")

    verify(username, "Username Field")
    verify(password, "Password Field")
    verify(login, "Login Field")

    username.send_keys("Student")
    password.send_keys("Password")
    login.click()
    time.sleep(5)

    driver.quit()
