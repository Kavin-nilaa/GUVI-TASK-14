# from selenium import webdriver
# from selenium.webdriver.support.wait import WebDriverWait
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support import expected_conditions as EC
#
# driver = webdriver.Chrome()
# driver.get("https://practice.expandtesting.com/login#google_vignette")
# driver.maximize_window()
#
# wait = WebDriverWait(driver,10)
#
# title = driver.title
# print(title)
# current_url = driver.current_url
# print(current_url)
#
# username = wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@name='username']")))
# username.send_keys("practice")
# password = wait.until(EC.visibility_of_element_located((By.XPATH,"//input[@name='password']")))
# password.send_keys("SuperSecretPassword!")
# submit = wait.until(EC.element_to_be_clickable((By.XPATH,"//button[starts-with(@name,'submit')]")))
# submit.click()
# driver.quit()
#

import time

from selenium import webdriver
from selenium.webdriver.common.by import By

driver=webdriver.Chrome()
driver.maximize_window()
driver.get("https://rahulshettyacademy.com/AutomationPractice/")

parentwindow=driver.current_window_handle

driver.find_element(By.CSS_SELECTOR,"#openwindow").click()

time.sleep(3)

all_windows=driver.window_handles

for window in all_windows:
    if window!=parentwindow:
        driver.switch_to.window(window)
        break

print(driver.current_url)
print(driver.title)

time.sleep(3)
driver.switch_to.window(parentwindow)
driver.quit()

time.sleep(10)