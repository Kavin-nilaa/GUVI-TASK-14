import time
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.maximize_window()

driver.get("https://practicetestautomation.com/contact/")
time.sleep(4)

driver.find_element(By.ID,"wpforms-161-field_0").send_keys("Helen")
time.sleep(4)
driver.find_element(By.NAME, "wpforms[fields][0][last]").send_keys("Keller")
time.sleep(4)
driver.find_element(By.XPATH,"//input[@class='wpforms-field-medium wpforms-field-required']").send_keys("helenkeller@gmail.com")
time.sleep(4)
driver.find_element(By.CSS_SELECTOR,"textarea[id='wpforms-161-field_2']").send_keys("Have a Good Day!")
time.sleep(4)
frame1=driver.find_element()
driver.find_element(By.CSS_SELECTOR,'div[class="recaptcha-checkbox-border"]').click()
time.sleep(4)
driver.find_element(By.CLASS_NAME,"wpforms-submit").click()
time.sleep(4)
