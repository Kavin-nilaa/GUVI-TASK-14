from selenium import webdriver
from selenium.webdriver.common.by import By
import time

from selenium.webdriver.support.select import Select

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://rahulshettyacademy.com/AutomationPractice/")

dropdown=driver.find_element(By.ID,"dropdown-class-example")
select=Select(dropdown)
#select.select_by_index(3)
#select.select_by_value("option1")
select.select_by_visible_text("Option2")

time.sleep(5)