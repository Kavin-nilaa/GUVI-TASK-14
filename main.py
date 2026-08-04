

import time
from selenium import webdriver
from selenium.webdriver.common.by import By
driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(5)
driver.get("https://www.saucedemo.com/")
driver.implicitly_wait(5)
driver.find_element(By.ID,"user-name").send_keys("standard_user")
driver.implicitly_wait(10)
driver.find_element(By.ID,"password").send_keys("secret_sauce")
driver.implicitly_wait(5)
driver.find_element(By.CLASS_NAME,"submit-button").click()
driver.implicitly_wait(5)
time.sleep(10)