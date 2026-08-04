from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
import time

driver=webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(15) #it will wait max 10 sec
driver.get("https://www.selenium.dev/selenium/web/web-form.html")
driver.find_element(By.ID,"my-text-id").send_keys("This is my text")
driver.find_element(By.XPATH,"//input[@type='password']").send_keys("Passsword")
driver.find_element(By.XPATH,"//textarea[@class='form-control']").send_keys("This is my textarea")
drop_down=driver.find_element(By.XPATH,"//select[@class='form-select']")
s= Select(drop_down)
s.select_by_visible_text("Two")
date_picker = driver.find_element(By.XPATH,"//input[@name='my-date']")
date_picker.send_keys("17/06/2026")

time.sleep(5)