import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://practicetestautomation.com/practice-test-login/")
textbox=driver.find_element(By.XPATH,"//input[@id='username']")

driver.execute_script("arguments[0].value='student';",textbox)

time.sleep(5)

password = driver.find_element(By.XPATH,"//input[@name='password']")
driver.execute_script("arguments[0].value='Password123';",password)

button=driver.find_element(By.CSS_SELECTOR,"button[class='btn']")
driver.execute_script("arguments[0].click();",button)

time.sleep(5)

driver.execute_script("window.scrollTo(0,800);")
time.sleep(5)