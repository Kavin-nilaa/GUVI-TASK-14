import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(4)

driver.find_element(By.XPATH,"//input[@id='username']").send_keys("student")
time.sleep(4)

driver.find_element(By.XPATH,"//input[@type='password']").send_keys("Password123")
time.sleep(4)

driver.find_element(By.XPATH,"//button[text()='Submit']").click()
time.sleep(4)