import time

from selenium import webdriver
# from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By


def verify(element,name):
    assert element.is_displayed(),f"{name} is not visible"
    assert element.is_enabled(),f"{name} is not enabled"


def test_first_program():

    # options: Options = Options()
    # options.add_argument("--headless")
    # driver = webdriver.Chrome( options = options)

    driver = webdriver.Chrome()
    driver.maximize_window()
    driver.get("https://practicetestautomation.com/practice-test-login/")
    username=driver.find_element(By.ID,"username")
    password=driver.find_element(By.ID,"password")
    login=driver.find_element(By.ID,"submit")

    verify(username,"Username")
    verify(password,"Password")
    verify(login,"Login")

    username.send_keys("student")
    password.send_keys("Password123")
    login.click()
    time.sleep(5)