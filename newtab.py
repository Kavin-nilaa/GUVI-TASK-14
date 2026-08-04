import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
time.sleep(4)

parenttab=driver.current_window_handle
#used to open new Tab
driver.switch_to.new_window("tab")
driver.get("https://www.amazon.in")

driver.switch_to.window(parenttab)
time.sleep(4)