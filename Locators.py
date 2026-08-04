import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(4)

driver.find_element(By.ID,"username").send_keys("student")
time.sleep(4)

driver.find_element(By.NAME,"password").send_keys("Password123")
time.sleep(4)

driver.find_element(By.CLASS_NAME,"btn").click()
time.sleep(4)

Header=driver.find_element(By.TAG_NAME,"h1")
print(Header.text)
time.sleep(4)

#driver.find_element(By.LINK_TEXT,"Log out").click()
driver.find_element(By.PARTIAL_LINK_TEXT,"out").click()
time.sleep(4)